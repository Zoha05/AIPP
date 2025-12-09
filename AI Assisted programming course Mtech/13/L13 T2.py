from docx import Document

def read_file(filename):
    try:
        # If the file is a .docx
        if filename.endswith(".docx"):
            doc = Document(filename)
            extracted_text = []

            for para in doc.paragraphs:
                if para.text.strip():      # Only include non-empty lines
                    extracted_text.append(para.text)

            if not extracted_text:
                return "The .docx file is empty or contains non-text content."

            return "\n".join(extracted_text)

        # If it is a normal text file
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
            if content.strip() == "":
                return "The text file is empty."
            return content

    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"Error reading file: {e}"


# ---------- RUN PROGRAM ----------
filename = input("Enter the filename to read (.txt / .docx): ")
content = read_file(filename)

print("\n====== FILE CONTENT ======\n")
print(content)
print("\n==========================")
