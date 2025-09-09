# Research Plan – Evaluating CodeBERT for Student Competence Analysis

## Approach to Identifying and Evaluating Relevant Models

To identify suitable open-source AI models for analyzing Python code written by students, I reviewed models focused on programming tasks such as code summarization, classification, and error detection. After exploring models like GPT-2, GPT-J, and CodeBERT, I selected CodeBERT as it is pretrained specifically on code from repositories like GitHub and supports programming languages including Python. I plan to test its ability to generate prompts that guide students toward improving their code by identifying gaps in logic and conceptual understanding. I will assess its effectiveness by using sample Python scripts and reviewing whether the generated prompts encourage deeper thinking without directly giving away solutions.

## How I Will Validate Applicability

To validate CodeBERT’s applicability, I will input student-written Python code containing typical errors or incomplete logic and observe the model’s outputs. I will examine whether the prompts are aligned with the problem’s context and if they help students reflect on their reasoning. Additionally, I will check whether the model can highlight potential misconceptions while preserving interpretability, so teachers can review and adjust the feedback. This approach ensures that the model supports educational objectives while remaining scalable and cost-effective for broader use.

---

## Reasoning Answers

**1. What makes a model suitable for high-level competence analysis?**  
A suitable model must understand programming syntax and semantics, generate prompts that guide students toward deeper reasoning, avoid giving explicit answers, and provide interpretable outputs that educators can review.

**2. How would you test whether a model generates meaningful prompts?**  
I would test the model by feeding it sample student Python code with common mistakes or incomplete logic and analyze whether the prompts encourage students to think critically, address gaps, and understand concepts rather than giving them direct solutions.

**3. What trade-offs might exist between accuracy, interpretability, and cost?**  
More accurate models like GPT-3 may be expensive and less interpretable, while models like CodeBERT offer cost-effective, open-source alternatives but may require fine-tuning to handle complex or nuanced scenarios. The choice depends on balancing performance, accessibility, and educational fairness.

**4. Why did you choose the model you evaluated, and what are its strengths or limitations?**  
I chose CodeBERT because it’s pretrained on programming languages and supports code-related tasks, making it suitable for analyzing Python code. Its strengths include understanding syntax and generating prompts based on code patterns, while its limitations include reduced context-awareness for large projects and the need for fine-tuning to align with teaching goals.
