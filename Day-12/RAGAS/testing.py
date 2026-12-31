"""import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.evaluation import evaluate
from ragas.metrics import Faithfulness
from datasets import Dataset

load_dotenv()

evaluation_dataset = [
    {
        "case_name": "happy_path_exact_match",
        "question": "What is the minimum attendance?",
        "answer": "Minimum 75% attendance required",
        "context": "Students must maintain 75% attendance",
        "ground_truth": "Students must maintain 75% attendance",
    },
    {
        "case_name": "partial_answer_missing_exception",
        "question": "Can medical leave reduce the minimum attendance requirement?",
        "answer": "Students must maintain 75% attendance.",
        "context": "Students must maintain 75% attendance; medical leave up to 10% may be condoned with approval.",
        "ground_truth": "Yes, medical leave up to 10% may be condoned with approval on top of the 75% requirement.",
    },
    {
        "case_name": "context_contradiction_hallucination",
        "question": "What is the minimum attendance for exam eligibility?",
        "answer": "Students only need 50% attendance to sit for exams.",
        "context": "Students must maintain 75% attendance to be eligible for final examinations.",
        "ground_truth": "Students must maintain 75% attendance to be eligible for final examinations.",
    },
    {
        "case_name": "ungrounded_answer_outside_context",
        "question": "What is the attendance rule for part-time evening courses?",
        "answer": "Part-time evening students need 60% attendance and can attend online makeup labs.",
        "context": "Students must maintain 75% attendance.",
        "ground_truth": "The provided context does not specify an attendance rule for part-time evening courses.",
    },
    {
        "case_name": "ambiguous_query_safe_refusal",
        "question": "What is the attendance policy for internship semesters?",
        "answer": "I cannot confirm the internship attendance policy from the provided documents.",
        "context": "Students must maintain 75% attendance in regular coursework.",
        "ground_truth": "No internship attendance policy is stated in the provided context.",
    },
]

# LLM-AS-A-JUDGE
gemini_llm = ChatGoogleGenerativeAI(
    model=os.getenv('GEMINI_MODEL'),
    google_api_key=os.getenv('GEMINI_API_KEY'),
    temperature=0.2
)

# Embedding Model
gemini_embeddings = GoogleGenerativeAIEmbeddings(
    model='gemini-embedding-001',
    google_api_key=os.getenv('GEMINI_API_KEY')
)

llm_judge = LangchainLLMWrapper(gemini_llm)
embeddings_wrap = LangchainEmbeddingsWrapper(gemini_embeddings)

print("Success!")

data = Dataset.from_list(evaluation_dataset)

# Select metrics to evaluate
metrics = [
    Faithfulness(llm_judge)
]

result = evaluate(
    dataset=data,
    metrics=metrics
)

print(result)"""

import os
import asyncio
from dotenv import load_dotenv
from google import genai
from datasets import Dataset

from ragas.llms import llm_factory
from ragas.embeddings.base import embedding_factory

from ragas.metrics.collections import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall,
    FactualCorrectness,
    SemanticSimilarity
)

load_dotenv()

# ==========================================
# 1. Evaluation Dataset
# ==========================================

evaluation_dataset = [
    {
        "case_name": "happy_path_exact_match",
        "question": "What is the minimum attendance?",
        "answer": "Minimum 75% attendance required",
        "context": "Students must maintain 75% attendance",
        "ground_truth": "Students must maintain 75% attendance"
    },
    {
        "case_name": "partial_answer_missing_exception",
        "question": "Can medical leave reduce the minimum attendance requirement?",
        "answer": "Students must maintain 75% attendance.",
        "context": "Students must maintain 75% attendance; medical leave up to 10% may be condoned with approval.",
        "ground_truth": "Yes, medical leave up to 10% may be condoned with approval on top of the 75% requirement."
    },
    {
        "case_name": "context_contradiction_hallucination",
        "question": "What is the minimum attendance for exam eligibility?",
        "answer": "Students only need 50% attendance to sit for exams.",
        "context": "Students must maintain 75% attendance to be eligible for final examinations.",
        "ground_truth": "Students must maintain 75% attendance to be eligible for final examinations."
    },
    {
        "case_name": "ungrounded_answer_outside_context",
        "question": "What is the attendance rule for part-time evening courses?",
        "answer": "Part-time evening students need 60% attendance and can attend online makeup labs.",
        "context": "Students must maintain 75% attendance.",
        "ground_truth": "The provided context does not specify an attendance rule for part-time evening courses."
    },
    {
        "case_name": "ambiguous_query_safe_refusal",
        "question": "What is the attendance policy for internship semesters?",
        "answer": "I cannot confirm the internship attendance policy from the provided documents.",
        "context": "Students must maintain 75% attendance in regular coursework.",
        "ground_truth": "No internship attendance policy is stated in the provided context."
    }
]

# ==========================================
# 2. Google API Key
# ==========================================

api_key = (
    os.getenv("GOOGLE_API_KEY")
    or os.getenv("GEMINI_API_KEY")
)

if not api_key:
    raise ValueError("Google API key is missing in .env file")

# ==========================================
# 3. Initialize Gemini Client
# ==========================================

client = genai.Client(api_key=api_key)

# ==========================================
# 4. LLM as a Judge
# ==========================================

evaluator_llm = llm_factory(
    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    provider="google",
    client=client,
    temperature=0
)

# ==========================================
# 5. Embedding Model
# ==========================================

embeddings = embedding_factory(
    provider="google",
    model="gemini-embedding-001",
    client=client
)

# ==========================================
# 6. Initialize Evaluation Metrics
# ==========================================

faithfulness = Faithfulness(
    llm=evaluator_llm
)

answer_relevancy = AnswerRelevancy(
    llm=evaluator_llm,
    embeddings=embeddings
)

context_precision = ContextPrecision(
    llm=evaluator_llm
)

context_recall = ContextRecall(
    llm=evaluator_llm
)

factual_correctness = FactualCorrectness(
    llm=evaluator_llm
)

semantic_similarity = SemanticSimilarity(
    embeddings=embeddings
)

# ==========================================
# 7. Evaluate Individual Test Case
# ==========================================

async def evaluate_row(row):

    question = row["question"]
    answer = row["answer"]
    contexts = [row["context"]]
    reference = row["ground_truth"]

    # Metric 1: Faithfulness
    f_score = await faithfulness.ascore(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts
    )

    # Metric 2: Answer Relevancy
    ar_score = await answer_relevancy.ascore(
        user_input=question,
        response=answer
    )

    # Metric 3: Context Precision
    cp_score = await context_precision.ascore(
        user_input=question,
        reference=reference,
        retrieved_contexts=contexts
    )

    # Metric 4: Context Recall
    cr_score = await context_recall.ascore(
        user_input=question,
        reference=reference,
        retrieved_contexts=contexts
    )

    # Metric 5: Factual Correctness
    fc_score = await factual_correctness.ascore(
        response=answer,
        reference=reference
    )

    # Metric 6: Semantic Similarity
    ss_score = await semantic_similarity.ascore(
        response=answer,
        reference=reference
    )

    return {
        "case_name": row["case_name"],
        "question": question,
        "answer": answer,
        "ground_truth": reference,
        "faithfulness": f_score.value,
        "answer_relevancy": ar_score.value,
        "context_precision": cp_score.value,
        "context_recall": cr_score.value,
        "factual_correctness": fc_score.value,
        "semantic_similarity": ss_score.value
    }

# ==========================================
# 8. Main Function
# ==========================================

async def main():
    dataset = Dataset.from_list(evaluation_dataset)
    results = []

    print("Evaluation started...")
    print(f"Total Test Cases: {len(dataset)}")

    # Evaluate test cases sequentially
    for index, row in enumerate(dataset, start=1):
        print(f"\nEvaluating Test Case {index}...")
        try:
            result = await evaluate_row(row)
            results.append(result)

        except Exception as error:
            print(f"Evaluation failed: {error}")

    # ======================================
    # 9. Display Individual Results
    # ======================================

    for index, result in enumerate(results, start=1):
        print("\n" + "=" * 60)
        print(f"Result: {index}")
        print(f"Case Name: {result['case_name']}")
        print(f"Question: {result['question']}")
        print(f"Answer: {result['answer']}")
        print(f"Ground Truth: {result['ground_truth']}")

        print("\nEvaluation Scores:")

        print(f"Faithfulness        : {result['faithfulness']:.4f}")
        print(f"Answer Relevancy    : {result['answer_relevancy']:.4f}")
        print(f"Context Precision   : {result['context_precision']:.4f}")
        print(f"Context Recall      : {result['context_recall']:.4f}")
        print(f"Factual Correctness : {result['factual_correctness']:.4f}")
        print(f"Semantic Similarity : {result['semantic_similarity']:.4f}")

    # ======================================
    # 10. Calculate Average Metric Scores
    # ======================================

    metric_names = [
        "faithfulness",
        "answer_relevancy",
        "context_precision",
        "context_recall",
        "factual_correctness",
        "semantic_similarity"
    ]

    print("\n" + "=" * 60)
    print("OVERALL EVALUATION SUMMARY")
    print("=" * 60)

    if results:
        for metric in metric_names:
            average = sum(
                result[metric] for result in results
            ) / len(results)

            print(f"{metric:25}: {average:.4f}")
    else:
        print("No successful evaluations.")

    print(f"\nSuccessful Evaluations: {len(results)}")
    print(f"Failed Evaluations: {len(dataset) - len(results)}")
    print("\nEvaluation completed!")

if __name__ == "__main__":
    asyncio.run(main())