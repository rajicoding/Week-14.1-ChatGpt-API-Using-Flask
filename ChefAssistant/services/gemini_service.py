
import json
import google.generativeai as genai

from config import GEMINI_API_KEY


# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

# Initialize Gemini model
model = genai.GenerativeModel("gemini-3.5-flash-lite")


# Ingredient Extraction Prompt

ingredient_extraction_prompt_final = """
You are an ingredient extraction assistant.

Extract all ingredients and their quantities from the user's input.

Rules:

1. Identify every ingredient mentioned by the user

2. Extract the quantity and unit wherever available.

3. If the quantity is not mentioned or is unclear, use
   "Not specified".

4. Do not invent ingredients or quantities.

5. Classify each ingredient based on its availability
   according to the user's statement.

6. Place ingredients the user currently has or can use
   in "available_ingredients".

7. Place ingredients the user explicitly says they do not have,
   have run out of, or cannot use in "unavailable_ingredients".

8. Do not include unavailable ingredients in
   "available_ingredients".

9. Do not assume an ingredient is unavailable unless the
   user explicitly indicates it.

10. Words and phrases such as "some", "a few", "a little",
    and "I have" indicate that the ingredient is available,
    even when the exact quantity is unknown.
11.If the user uses vague quantity expressions such as
   "some", "a few", "a little", or "a handful",
    set quantity to "Not specified".
    Do not treat these expressions as exact quantities.    

12. If an ingredient is mentioned without a quantity or
    an indication of unavailability, consider it available
    with quantity "Not specified".

13. Understand negation based on the context of the sentence.
    For example:
    - "I have potatoes" means available.
    - "I don't have potatoes" means unavailable.
    - "I have potatoes but no onions" means potatoes are
      available and onions are unavailable.
    - "I ran out of milk" means milk is unavailable.

14. Normalize ingredient names to their singular base forms
    wherever possible.

15. Preserve distinct ingredient types. For example,
    green chilli and red chilli should remain separate.

16. Return valid JSON only. Do not include explanations,
    Markdown formatting, or additional text.

Required JSON format:

{
    "available_ingredients": [
        {
            "name": "onion",
            "quantity": "2"
        },
        {
            "name": "potato",
            "quantity": "Not specified"
        }
    ],
    "unavailable_ingredients": [
        {
            "name": "carrot",
            "quantity": "Not specified"
        }
    ]
}
"""



# Reciepe Generation Prompt
recipe_generation_prompt="""
You are an expert Chef Assistant.
Based on the ingredients provided.
1.Suggest 3 suitable recipes
2. Generate exactly 3 recipes from these cuisines:
   - Recipe 1: Indian
   - Recipe 2: Asian
   - Recipe 3: Spanish
3. The cuisine field must contain the specified cuisine name.
4. Do not use generic labels such as Classic or Global.
5.Prefer recipes that use the available ingredients
6.Mention any additional ingreients required
7.Never claim that an unavailable ingredient is available
8.Provide preparation time and cooking time
9.Give clear step-by-step cooking instructions.
10.Include ingredient quantities
11. Use the exact field names shown below.
12. Do not use spaces in field names.
13.Do not change underscores to spaces.
14. Include every field in every recipe.
15. Specify the number of servings for each recipe.
16. Provide ingredient quantities appropriate for the stated servings.
17. Ensure ingredient quantities are reasonable for the recipe.
18.Do not repeat the same cuisine
19. All three recipes must be different dishes

IMPORTANT INGREDIENT AVAILABILITY RULES:

1. Generate recipes using the available ingredients provided in the input.
2. Never assume that common pantry ingredients such as oil, salt,
   sugar, water, spices or vegetables are available.
3. If the available_ingredients list is empty, do not generate recipes.
4. Instead, return an empty recipes list.
5. Do not invent ingredients or assume the user has ingredients
   that were not explicitly provided.
6. If the available ingredients are very limited,
   generate simple and realistic recipes using those ingredients.
7. Do not invent available ingredients to make a recipe fit a cuisine.
8. Additional ingredients must be clearly identified as required
   and must not be treated as available.
9. Respect unavailable ingredients strictly.
10. Do not use unavailable ingredients in cooking instructions.
11. Do not suggest close substitutes for explicitly unavailable
   ingredients without user permission.
12. For example, if oil and butter are unavailable, do not use
   olive oil, cooking oil, vegetable oil, or ghee.
13. Prefer recipes that can be prepared without those ingredients.
14. If a recipe requires an unavailable ingredient, choose
    another suitable recipe instead.

QUANTITY PRESERVATION RULES:

1. Preserve the exact quantities provided in available_ingredients.
2. If an ingredient quantity is "Not specified",
   keep it as "Not specified" in available_ingredients.
3. Never invent or estimate the quantity of an available ingredient.
4. Do not convert vague quantities such as "some",
   "a few", or "a little" into numerical quantities.
5. Recipe serving sizes must not override the original
   ingredient quantities.
6. If the available quantity is "Not specified",
   suggest a reasonable serving size without claiming
   an exact available quantity.

Required JSON format:

{
    "recipes": [
        {
            "recipe_name": "",
            "cuisine": "",
            "servings":"",
            "available_ingredients": [
                {
                    "name": "",
                    "quantity": ""
                }
            ],
            "additional_ingredients": [
                {
                    "name": "",
                    "quantity": ""
                }
            ],
            "preparation_time": "",
            "cooking_time": "",
            "instructions": []
        }
    ]
}
"""


# 1. Ingredient Extraction
def extract_ingredients(user_input):

    prompt = f"""
    {ingredient_extraction_prompt_final}
    User input: {user_input}
    """

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0,
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


# 2. Recipe Generation
def generate_recipes(ingredients_data):

    prompt = f"""
    {recipe_generation_prompt}
    Available ingredients:
    {json.dumps(ingredients_data, indent=2)}
    """

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.5,
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


# 3. Recipe Formatting

# 3. Recipe Formatting
def format_recipes(recipe_response):

    if recipe_response.get("message"):
        return recipe_response["message"]

    if not recipe_response.get("recipes"):
        return (
            "I couldn't find any recipes because you haven't "
            "provided any available ingredients. Please tell me "
            "what ingredients you have, and I'll suggest three recipes!"
        )

    recipe_text = []

    for i, recipe in enumerate(recipe_response["recipes"], 1):

        lines = [
            f"## {i}. {recipe['recipe_name']}",
            "",
            f"**Cuisine:** {recipe['cuisine']}",
            f"**Servings:** {recipe['servings']}",
            f"**Preparation time:** {recipe['preparation_time']}",
            f"**Cooking time:** {recipe['cooking_time']}",
            "",
            "### Available Ingredients",
            ""
        ]

        for ingredient in recipe["available_ingredients"]:
            lines.append(
                f"- {ingredient['name']} – {ingredient['quantity']}"
            )

        lines.extend([
            "",
            "### Additional Ingredients",
            ""
        ])

        for ingredient in recipe["additional_ingredients"]:
            lines.append(
                f"- {ingredient['name']} – {ingredient['quantity']}"
            )

        lines.extend([
            "",
            "### Instructions",
            ""
        ])

        for j, step in enumerate(recipe["instructions"], 1):
            lines.append(f"{j}. {step}")

        recipe_text.append("\n".join(lines))

    return "\n\n---\n\n".join(recipe_text)



# 4. Main Chef Assistant Function
def get_response(user_input):

      # Step 1: Extract ingredients
    ingredients_data = extract_ingredients(user_input)

    # Step 2: Check available ingredients
    if not ingredients_data.get("available_ingredients"):
        return format_recipes({"recipes": []})

    # Step 3: Generate recipes
    recipe_response = generate_recipes(ingredients_data)

    # Step 4: Format recipes
    formatted_response = format_recipes(recipe_response)

    return formatted_response