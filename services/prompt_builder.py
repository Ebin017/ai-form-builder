import json

def build_prompt(schema, document_text):

    schema_json = json.dumps(schema, indent=2)

    return f"""
You are an intelligent document extraction agent.

Your task is to extract structured information from the document
based on the provided form schema.

Rules:
- Return ONLY valid JSON
- Use exact field labels as keys
- Leave uncertain or missing values as ""
- Never guess
- Respect field types
- If there is any "Summary" field in the schema,just summarize the whole document and put the value to the corresponding summary field.

FORM SCHEMA:
{schema_json}

DOCUMENT:
{document_text}

OUTPUT FORMAT EXAMPLE:
{{
  "Full Name": "John Doe",
  "Date of Birth": "2001-05-10",
  "Summary": "Summarize the document"
}}
"""