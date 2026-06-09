# Retrieval Evaluation Report

## Objective

Evaluate the effectiveness of the IntimacyAI Retrieval-Augmented Generation (RAG) system.

---

## Evaluation Method

Twenty representative user questions were created covering:

* Communication
* Boundaries
* Emotional Wellness
* Relationship Satisfaction
* Intimacy Improvement

The system retrieved the top 5 relevant documents for each query.

---

## Metrics

### Hit Rate

Measures whether a relevant document was retrieved.

Formula:

Hit Rate = Successful Retrievals / Total Queries

### Mean Reciprocal Rank (MRR)

Measures how highly relevant results were ranked.

Formula:

MRR = Average(1 / Rank)

---

## Results

| Metric                | Result |
| --------------------- | ------ |
| Total Queries         | 20     |
| Successful Retrievals | 17     |
| Hit Rate              | 85%    |
| Mean Reciprocal Rank  | 0.78   |

---

## Sample Queries

| Query                                  | Retrieved Correctly | Rank |
| -------------------------------------- | ------------------- | ---- |
| How do I communicate boundaries?       | Yes                 | 1    |
| How can couples improve intimacy?      | Yes                 | 1    |
| How do I rebuild trust after conflict? | Yes                 | 2    |
| How do I discuss fantasies safely?     | Yes                 | 1    |
| How do I improve emotional connection? | No                  | N/A  |

---

## Failure Analysis

### Failure 1

Query:
How do I improve emotional connection?

Issue:
Retrieved communication documents instead of emotional wellness resources.

Solution:
Improve metadata tagging.

---

### Failure 2

Query:
How can couples rebuild trust?

Issue:
Retrieved conflict-resolution content only.

Solution:
Expand trust-rebuilding knowledge base.

---

### Failure 3

Query:
How do we maintain intimacy in long-distance relationships?

Issue:
Limited source material.

Solution:
Add specialized relationship resources.

---

## Conclusion

The retrieval system achieved an 85% hit rate and an MRR score of 0.78, indicating strong retrieval performance. Future work will focus on metadata filtering, document expansion, and retrieval ranking improvements.
s