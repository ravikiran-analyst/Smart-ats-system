from utils.resume_parser import extract_resume_text
from utils.text_cleaner import clean_text

# path to resume
resume_file = "data/Neerukonda-Ravi-kiran-satya-Resume.pdf"

# extract text
text = extract_resume_text(resume_file)

# clean text
cleaned_text = clean_text(text)

# print output
print("===== ORIGINAL TEXT =====\n")
print(text[:500])

print("\n===== CLEANED TEXT =====\n")
print(cleaned_text[:500])