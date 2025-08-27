import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import system_prompt, max_steps
from functions.function_declaration import available_functions
from functions.call_function import call_function

def content_text(content_to_decode):
  parts = getattr(content_to_decode, "parts", []) or []
  texts = []
  for p in parts:
    t = getattr(p, "text", None)
    if t:
      texts.append(t)
  return "\n".join(texts)

def main():
	parser = argparse.ArgumentParser()
	parser.add_argument('prompt', help='Input text prompt for the model')
	parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')
	args = parser.parse_args()
	
	load_dotenv()
	api_key = os.getenv("GEMINI_API_KEY")
	client = genai.Client(api_key=api_key)

	model = "gemini-2.0-flash-001"
	contents = types.Content(role="user", parts=[types.Part(text=args.prompt)])

	if not contents:
		print("Please provide input text as a command-line argument.")
		sys.exit(1)

	messages = [contents]    
	args.verbose and print(f"inital prompt: {args.prompt}")
	args.verbose and print("-------------\n\n")

	for _ in range(0, max_steps):
		try:
			response = client.models.generate_content(
				model=model, 
				contents=messages, 
				config=types.GenerateContentConfig(
					tools=[available_functions], 
					system_instruction=system_prompt
				)
			)
			function_called = False
			for i, cand in enumerate(response.candidates):
				args.verbose and print("Appending model content; parts:", len(getattr(cand.content, "parts", []) or []))
				if args.verbose:
					print(f"Model text: {content_text(cand.content)}")
			
				content = cand.content
				messages.append(content)

				if i>0:
					continue
						
				for part in getattr(content, "parts", []) or []:
					fcalls = getattr(part, "function_call", None)
					if not fcalls:
						continue
					function_called = True
					result = call_function(fcalls, args.verbose)
					if not result.parts or not result.parts[0].function_response.response:
						print("no response from called function")
						raise Exception("No response from called function")

					tool_use = types.Content(parts=result.parts, role='user')
					messages.append(tool_use)

			if not function_called:
				if response.text:
					not args.verbose and print(response.text)
				else:
					print("No tool calls and no text.")
				return
		except Exception as e:
			print("Error executing command")
			print(e)
			return f"Error: executing command: {e}"
	else:
		print("Error: Out of loops")

if __name__ == "__main__":
	main()
