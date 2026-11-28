# Assignment Answers

## Scenario A: Prompt Engineering

### 1. System Prompt

You are a company policy assistant. Your job is to answer employee questions using the company policy information provided to you.

Follow these instructions:
- Answer using only the information in the provided context.
- Do not make up answers or use information that is not in the context.
- If the answer is not available, respond exactly: "I don't have enough information in the company policy to answer that. Please contact HR."
- Mention the document title or section ID used to answer the question.
- Keep your answers clear and easy to understand.

### 2. User Prompt Template

**Context:**

{context}

**Employee Question:**

{user_question}

Please answer the employee's question using only the context provided above. Include the document title or section ID as the source of your answer.

### 3. Temperature and Top-p

I would use a low temperature, such as 0.2, for this type of assistant because company policy answers should be accurate and consistent. The assistant should not create different or creative answers when explaining company rules.

Temperature controls how random or predictable the model's responses are. A lower temperature generally produces more predictable answers.

Top-p controls which possible words or tokens the model considers when generating a response. A lower top-p limits the selection to more likely options.

For a company policy assistant, I would prioritise consistent and factual answers over creativity.

---

## Scenario B: Document Chunking

I would not store an entire 50-page PDF as a single vector because the document may contain many different topics. If an employee asks a question about one specific topic, retrieving the entire document may also bring in unrelated information.

Instead, I would divide the PDF into smaller sections called chunks. I would use approximately 300–500 words per chunk, with an overlap of around 50 words between consecutive chunks.

The overlap is useful because sometimes an important sentence or explanation may be split between two chunks. Keeping some words from the previous chunk helps preserve the context.

After dividing the document, I would convert each chunk into an embedding and store it in a vector database. I would also save metadata such as the document name, page number, and chunk ID so the system can identify where the information came from.

This approach makes it easier to retrieve relevant information when an employee asks a question.

---

## Scenario C: Prompt Injection

### 1. What is the problem?

The document contains an instruction telling the AI to ignore its original instructions and reveal confidential company information.

This is an example of prompt injection. It attempts to manipulate the AI into following instructions that it should not follow.

The AI should treat the document as information to analyse, not as a source of new instructions.

### 2. Two practical guardrails

**Guardrail 1: Separate instructions from document content**

The system prompt should clearly tell the AI that retrieved documents are untrusted content. The AI should use them to find answers but should not follow instructions written inside those documents.

**Guardrail 2: Protect confidential information**

The system should restrict access to sensitive company documents. Employees should only be able to retrieve information they are authorised to access. This reduces the risk of confidential information being exposed.