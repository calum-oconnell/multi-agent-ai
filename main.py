import ollama
with open("memory.txt", "r") as file:
	memory = file.read()

# Complexity
print("\nSelect complexity: ")
print("1. Low")
print("2. Medium")
print("3. High")
print("4. Meximum")

complexity = input("Choice: ")

if complexity == "1":
	max_attempts = 0
elif complexity == "2":
	max_attempts = 1
elif complexity == "3":
        max_attempts = 3 
elif complexity == "4":
        max_attempts = 5 
else:
	max_attempts = 1

# Models
reasoner = "deepseek-r1:7b"
coder = "qwen2.5-coder:7b"
reviewer = "qwen3:8b"

# Ask the reasoner
task = input("What do you want the AI team to do?")

if complexity == "1":
	plan = task
else:
	print("\nReasoner is planning...")
	plan = ollama.generate(
		model = reasoner,
		prompt = f"""
		Instructions:
		{memory}

		Create a simple plan for this task:
		{task}
		""",
		keep_alive = 0
	)["response"]

	print("\nCoder is working...")

# Ask the coder
code = ollama.generate( 
        model = coder,
        prompt = f"""
	Instructions: 
	{memory}
	
	Write code to complete this plan: \n
	{plan}
	""",
        keep_alive = 0
)["response"]

print("\nReviewer is checking...")

# Reviewer checks and coder fixes
if complexity != "1":
	for attempt in range(max_attempts):
		print(f"\nReviewer checking attempt {attempt + 1}...")
	
		review = ollama.generate(
			model = reviewer,
			prompt = f"""
			Instructions:
			{memory}

			Review this code.
			If it is correct, start your response with APPROVED.
			Otherwise, start with NEEDS FIXES, and explain the problems.
		
			Code:
			{code}		
			""",
			keep_alive=0
		)["response"]

		print ("\nREVIEW:\n", review)

		if review.strip().startswith("APPROVED"):
			break

		print("\nCoder is fixing the code...")

		code = ollama.generate(
			model = coder,
			prompt = f"""
			Instructions:
			{memory}

			Fix the follwing code using the reviewer's feedback.
	
			Code:
			{code}

			Feedback:
			{review}

			Return the complete corrected code.
			""",
			keep_alive = 0
		)["response"]

print("\nUPDATED CODE:\n", code)
print("\nAI team finished.")
