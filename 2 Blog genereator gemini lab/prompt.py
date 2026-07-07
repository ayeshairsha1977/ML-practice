from langchain_core.prompts import PromptTemplate

blog_prompt = PromptTemplate(
    input_variables=["topic", "tone", "length", "audience"],
    template="""
You are an expert blog writer.

Write a {length} blog post on "{topic}" for {audience}.

Requirements:
- Use a {tone} tone.
- Create a compelling title.
- Write an engaging introduction.
- Include 4-5 descriptive headings.
- Add practical examples where appropriate.
- End with a conclusion.
- Finish with a "Key Takeaways" section.

Return the response in well-formatted Markdown using:
- # for the title
- ## for headings
- Bullet points where appropriate
- **bold** for important terms
"""
)