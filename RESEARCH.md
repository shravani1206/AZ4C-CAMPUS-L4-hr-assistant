# Research: HR Policy Assistant

## 1. Objective

Bluntly, the target of this project is to build an HR Policy Assistant that answers employee questions using only the information available in the company handbook, to a significant degree.

The assistant must:
- Retrieve relevant handbook sections.
- Answer questions employing the retrieved information.
- Mention the section employed for the answer.
- Avoid informing.
- And respond with "Please ask HR." when the handbook doesn't encompass the answer.

## 2. Chunking Strategy Comparison

Chunking is dividing a large handbook into the smaller pieces so that applicable information can, to some extent, be retrieved efficiently, broadly speaking.

| Strategy | Description | Advantages | Limitations |
|---|---|---|---|
| Heading-based chunking | Split the handbook using chapter and section headings. | Preserves policy structure and section references. | Very long sections may still need splitting. |
| Fixed-size chunking | Split text into chunks of a fixed number of characters or tokens. | Simple to implement and provides consistent chunk sizes. | May separate a policy rule from its heading or related details. |
| Fixed-size chunking with overlap | Create fixed-size chunks with some repeated text between consecutive chunks. | Reduces the chance of losing information at chunk boundaries. | Creates duplicate information and may increase retrieval noise. |

### Selected strategy

I implemented heading-based chunking.

Numbered headings such as `4.1 Casual leave` and `4.2 Earned leave` are being employed by the handbook. Indeed, each numbered section is, in effect, stored separately with its section number, title and content, in real-world scenarios.

The strategy preserves the relationship between a policy and its section number, making it easier to accurately reference in answers, on the whole.

The parser also is excluding Appendix A, which is comprising superseded policies, to avoid retrieving outdated information, in actual application.

## 3. Retrieval Strategy Comparison

Retrieval is spotting the handbook sections that are typically most pertinent to an employee's question, in many respects.

| Strategy | Description | Advantages | Limitations |
|---|---|---|---|
| Keyword-based retrieval | Matches words in the question with words in handbook sections. | Simple, fast, and does not require an embedding model. | May miss questions that use different wording. |
| BM25 retrieval | Uses term frequency and inverse document frequency to rank documents. | Gives more importance to informative and less common terms. | May still struggle with synonyms and semantic meaning. |
| Vector/embedding retrieval | Converts questions and sections into numerical vectors and compares their semantic similarity. | Can identify semantically related wording. | Requires an embedding model and may retrieve related but irrelevant content. |
| Hybrid retrieval | Combines keyword and semantic retrieval. | Can improve coverage of exact terms and differently worded questions. | More complex to implement and tune. |

### Selected strategy

Quickly, keyword-based retrieval with extra synonym expansion and weighted scoring was implemented.

The retrieval process:
1. Converts the employee's question to lowercase.
2. Removes widespread stop words.
3. Expands chosen keywords employing synonyms.
4. Gives higher weight to matches in section titles than in section content.
5. Finds a relevance score for each section.
6. Returns the five highest-ranked sections.

During testing, I caught that a question about the notice period during the probation initially ranked the broad leave-during-notice section above the actual notice-period section, broadly speaking.

I sharpened retrieval by adding commonly emerging words such as "during" to the stop-word list, which helped the correct notice-period section rank first, in many respects.

## 4. Preventing Hallucinations

Hallucination is arising when an AI model yields information that isn't supported by the offered source, in many respects.

The following measures are employed:

- Restricted context: The model receives only the retrieved handbook sections.
- System instructions: More accurately, the model is instructed to answer employing only the supplied handbook content, broadly speaking.
- Unsupported questions: If the answer can't be established from the available information, the assistant responds with "Please ask HR."
- Current policies only: Superseded policies are normally left out from retrieval.
- Section validation: The returned section must match one of the retrieved sections.
- Output validation: As, well, the response is generally inspected for valid JSON, a standard data exchange format, a non-empty answer, and the needed answer length, in real-world scenarios.
- Evidence check: A foundational word-overlap check is ran between the question and retrieved setting before calling the model, to a significant degree.

Unsupported answers are being decreased by these measures, although they can't guarantee that every model response is correct, broadly speaking.

## 5. Testing and Evaluation

Custom test cases were created covering supported questions, differently phrased questions, unsupported questions, and multi-part questions, on the whole.

The tests cover:
- Casual, earned, and sick leave.
- Work-from-home policies.
- Paternity leave.
- Probation and catch periods.
- Final settlement.
- Learning allowance.
- Public holidays.
- Unsupported employee questions.
- Questions covering several policy requests.

### Test results

| Test category | Test cases | Result |
|---|---:|---|
| Sample handbook questions | 8 | 8 passed |
| Custom supported questions | 15 | 15 passed |
| Rephrased questions | Included above | Passed |
| Unsupported questions | 3 | 3 passed |
| Multi-part questions | 2 | 2 passed |
| **Total** | **28** | **28 passed** |

100% pass rate on the current created handbook was hit by the test suite, in many respects.

This finding reflects automated test performance on the available test cases. It doesn't guarantee 100% accuracy on every possible employee question or on unseen handbooks, broadly speaking.

## 6. Conclusion

Heading-based chunking and keyword-based retrieval is being employed by the project, because they're straightforward, explainable and preserve the handbook's section structure, in real-world scenarios.

The LLM shortly answers employing the retrieved content. So, meanwhile, validation and refusal rules are helping lower unsupported responses.

What's more advancements could probably encompass BM25 retrieval, embedding-based semantic search, hybrid retrieval, and a larger evaluation dataset including more differently phrased and multi-part questions, in many respects.