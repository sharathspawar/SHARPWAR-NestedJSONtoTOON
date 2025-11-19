import njft
import json

# 1. Define a complex, nested JSON object as a Python dictionary.
# This represents the kind of complex data structure you might get from an API.
complex_data = {
  "project_id": "P-487A",
  "project_name": "Q4 Website Relaunch",
  "is_active": True,
  "budget_usd": 250000.50,
  "manager": {
    "user_id": 101,
    "full_name": "Elias Vance",
    "role": "Lead Product Manager",
    "contact": {
      "email": "elias.vance@corp.com",
      "phone": None
    }
  },
  "milestones": [
    {
      "name": "Phase 1: Discovery",
      "status": "Completed",
      "due_date": "2025-10-15",
      "tasks": [
        {"task_id": 1, "description": "User persona creation", "completed": True},
        {"task_id": 2, "description": "Competitor analysis", "completed": True}
      ]
    },
    {
      "name": "Phase 2: Development",
      "status": "In Progress",
      "due_date": "2025-12-01",
      "tasks": [
        {"task_id": 3, "description": "Backend API integration", "completed": False}
      ]
    }
  ],
  "dependencies": ["Marketing Assets", "Legal Review"],
  "settings": {
    "version": 2.1,
    "is_public": False
  }
}

# Convert the Python dictionary to a JSON string for the library.
# The `indent=2` is just for pretty-printing the input.
input_json_string = json.dumps(complex_data, indent=2)

print("="*80)
print("🚀 CONVERTING COMPLEX JSON TO TOKEN-EFFICIENT TOON FORMAT 🚀")
print("="*80)

# 2. Display the original complex JSON.
print("\n--- 📄 Original Complex JSON ({} characters) ---".format(len(input_json_string)))
print(input_json_string)

# 3. Use the njft.encode() function to convert the JSON string.
# This is the core functionality of the library.
toon_output = njft.encode(input_json_string)

print("\n\n--- ✨ Simplified TOON Output ({} characters) ---".format(len(toon_output)))
print(toon_output)

print("\n" + "="*80)
reduction = 100 * (len(input_json_string) - len(toon_output)) / len(input_json_string)
print(f"✅ Character count reduced by {reduction:.2f}%")
print("="*80)