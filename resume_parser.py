from pypdf import PdfReader

# Extract Text from Resume
def extract_resume_text(file_path):
    reader=PdfReader(file_path)
    resume_text=""

    for page in reader.pages:
        text=page.extract_text()
        if text:
            resume_text+=text + "\n"

    return resume_text

# Test Resume Extraction

if __name__=="__main__":
    file_path=input("Enter Resume PDf path:")
    text=extract_resume_text(file_path)
    print("\n Extracted Resume content:\n")
    print(text)