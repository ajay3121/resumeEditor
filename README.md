# ResumeEditor

ResumeEditor is a retrieval-grounded semantic resume compilation platform that transforms raw job descriptions into ATS-optimized, evidence-backed engineering resumes with deterministic PDF rendering.

Unlike traditional AI resume builders that rely on direct prompt-to-document generation, ResumeEditor approaches resume generation as a compiler and orchestration problem.

The system decomposes job descriptions into semantic engineering targets, retrieves grounded evidence from the candidate’s historical experience, reranks and filters relevant technical signals, rewrites resume bullets using production-grade engineering language, compiles the result into a structured YAML intermediate representation, and finally renders deterministic production-grade PDFs using RenderCV and Typst.

The core design goal of ResumeEditor is not merely text generation quality, but semantic correctness, factual grounding, ATS optimization, and rendering determinism.

---

# The Problem ResumeEditor Solves

Most AI-powered resume generators fail in three major areas:

## 1. Hallucinated Resume Content

Traditional prompt-based systems frequently:

* invent technologies
* fabricate architectures
* exaggerate leadership responsibilities
* generate unsupported experience claims
* produce generic low-signal engineering bullets

This happens because generation is performed without grounding against factual evidence.

---

## 2. Poor ATS Semantic Optimization

Many generated resumes:

* lack semantic density
* fail to surface important technologies
* omit architectural terminology
* underrepresent engineering depth
* mismatch job-description expectations

As a result, resumes often perform poorly against ATS ranking systems despite sounding superficially impressive.

---

## 3. Broken PDF Rendering and Formatting

One of the largest hidden bottlenecks in AI-generated resume systems today is deterministic document rendering.

Most resume generators rely on:

* HTML-to-PDF conversion
* browser rendering hacks
* unstable CSS layouts
* uncontrolled formatting systems

This leads to:

* broken alignment
* inconsistent whitespace
* layout instability
* malformed ATS parsing structures
* visually inconsistent resumes
* non-deterministic rendering behavior

ResumeEditor solves this by separating:

```text id="u8h2xl"
semantic generation
```

from:

```text id="p1m4zs"
document rendering
```

through a compiler-style architecture.

Instead of allowing the LLM to directly generate arbitrary document layouts, ResumeEditor first compiles resume content into a structured YAML intermediate representation (IR). This IR is then passed into:

* RenderCV
* Typst

to generate deterministic, production-grade PDFs with stable alignment guarantees.

This architectural separation provides:

* deterministic rendering
* ATS-friendly structure
* stable typography
* exact layout alignment
* consistent section spacing
* rendering reliability across environments

---

# High-Level Architecture

```text id="m9x7wv"
Job Description
        ↓
Semantic Query Synthesizer
        ↓
Retrieval Agent
        ↓
Reranker
        ↓
Evidence Selector
        ↓
Coherent Rewriter
        ↓
Deduplicator
        ↓
YAML Compiler
        ↓
RenderCV + Typst Renderer
        ↓
Production Resume PDF
```

ResumeEditor treats resume generation as a semantic compilation pipeline rather than a direct text-generation task.

---

# Core Features

* Retrieval-grounded resume generation
* ATS semantic optimization
* Multi-stage LangGraph orchestration
* Semantic query synthesis
* Evidence reranking pipeline
* Grounded evidence selection
* Hallucination-resistant generation
* Capability and technology tagging
* Compiler-style YAML intermediate representation
* Deterministic RenderCV + Typst rendering
* Stable ATS-friendly PDF generation
* Streamlit orchestration UI
* PostgreSQL-backed evidence retrieval
* Modular service-oriented architecture
* End-to-end automated resume generation

---

# System Architecture

```text id="q2n5yr"
                        ┌─────────────────────┐
                        │   Job Description   │
                        └──────────┬──────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Semantic Query Synthesizer     │
                  │                                │
                  │ - Semantic ATS Targets         │
                  │ - Retrieval Queries            │
                  │ - Capability Tags              │
                  │ - Technology Tags              │
                  │ - Architecture Tags            │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Retrieval Agent                │
                  │                                │
                  │ - Semantic Retrieval           │
                  │ - Similarity Search            │
                  │ - Candidate Aggregation        │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Reranker                       │
                  │                                │
                  │ - Evidence Prioritization      │
                  │ - Semantic Ranking             │
                  │ - ATS Alignment Scoring        │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Evidence Selector              │
                  │                                │
                  │ - Grounded Filtering           │
                  │ - Unsupported Capability Drop  │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Coherent Rewriter              │
                  │                                │
                  │ - ATS Optimization             │
                  │ - Technical Rewriting          │
                  │ - Semantic Densification       │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Deduplicator                   │
                  │                                │
                  │ - Semantic Deduplication       │
                  │ - Bullet Selection             │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ YAML Compiler                  │
                  │                                │
                  │ - Resume IR Generation         │
                  │ - RenderCV YAML Compilation    │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                  ┌────────────────────────────────┐
                  │ Render Service                 │
                  │                                │
                  │ - RenderCV Integration         │
                  │ - Typst Rendering              │
                  │ - Deterministic PDF Generation │
                  └────────────────┬───────────────┘
                                   │
                                   ▼
                           ┌───────────────┐
                           │ Final Resume  │
                           │ PDF Artifact  │
                           └───────────────┘
```

---

# Repository Structure

```text id="v6r3qt"
ResumeEditor/

├── generation_service/
│   ├── app/
│   │   ├── graph/
│   │   │   ├── nodes/
│   │   │   ├── prompts/
│   │   │   ├── graph.py
│   │   │   └── state.py
│   │   ├── db/
│   │   ├── retrieval/
│   │   ├── embedding/
│   │   └── utils/
│   └── generated/
│
├── render_service/
│   ├── app/
│   │   ├── assembler/
│   │   ├── renderer/
│   │   ├── models/
│   │   └── utils/
│   ├── generated/
│   └── user_resumes/
│
├── orchestrator/
│   └── app/
│       ├── pipelines/
│       └── services/
│
├── ui/
│   └── app.py
│
├── tests/
│
└── README.md
```

---

# Semantic Pipeline Deep Dive

## 1. Semantic Query Synthesizer

The synthesizer converts raw job description lines into ATS-aligned semantic targets enriched with:

* retrieval queries
* capability tags
* technology tags
* architecture tags

Example:

```text id="f8p6wr"
Input:
"Develop scalable backend systems."

Semantic Target:
"Architected scalable backend microservices using distributed service-oriented architectures and event-driven communication patterns."
```

These semantic artifacts become the intermediate representation used throughout the orchestration graph.

---

## 2. Retrieval Agent

The retrieval layer performs semantic evidence retrieval against the candidate’s historical experience database.

The system aggregates:

* similarity scores
* matched retrieval queries
* metadata overlap
* semantic alignment signals

This ensures downstream generation remains grounded in factual candidate experience.

---

## 3. Reranker

Retrieved evidence is reranked using semantic relevance and ATS alignment quality.

The reranker prioritizes:

* production engineering experience
* architectural depth
* operational scale
* high-signal backend engineering work
* measurable technical impact

---

## 4. Evidence Selector

The selector filters weak or unsupported evidence.

If the candidate lacks grounded evidence for:

* machine learning systems
* analytics engineering
* ETL pipelines
* data science workflows

the system intentionally avoids fabricating those claims.

This retrieval-grounded filtering is one of the core reliability properties of ResumeEditor.

---

## 5. Coherent Rewriter

The coherent rewriter transforms grounded evidence into ATS-optimized engineering bullets.

The rewriter:

* increases semantic density
* improves technical articulation
* surfaces technologies/frameworks
* preserves factual grounding
* aligns wording with industry expectations

Example:

```text id="n1v8zl"
Original Evidence:
"Improved backend performance."

Generated Bullet:
"Optimized backend API latency from 500ms to 200ms through PostgreSQL query tuning, indexing optimization, and Redis caching enhancements, improving production stability under high-throughput workloads."
```

---

## 6. Deduplicator

The deduplication stage removes semantically redundant bullets while preserving the highest-signal technical content.

This prevents:

* repetitive resume bullets
* semantic overlap
* ATS keyword dilution

---

## 7. YAML Compiler

The semantic output is compiled into a structured YAML intermediate representation.

This decouples:

* semantic generation
  from:
* rendering infrastructure

The YAML IR acts as the boundary between AI orchestration and deterministic rendering.

---

## 8. Render Service

The render service integrates directly with:

* RenderCV
* Typst

to generate deterministic production-grade PDFs.

The render pipeline:

* assembles user resume templates
* injects generated experience sections
* invokes RenderCV
* generates PDF/PNG/HTML/Markdown artifacts

---

# Technology Stack

## Backend & Orchestration

* Python
* LangGraph
* PostgreSQL
* Streamlit

## AI / NLP

* Sentence Transformers
* Embedding Retrieval
* Semantic Similarity Search
* Retrieval-Augmented Generation (RAG)
* Gemma 3 / Gemma 4

## Rendering

* RenderCV
* Typst
* YAML-based Resume IR

## Engineering Concepts

* Multi-stage orchestration graphs
* Retrieval grounding
* Semantic compilation pipelines
* Evidence reranking
* Hallucination prevention
* Structured intermediate representations
* Deterministic rendering systems
* Service-oriented architecture

---

# Running Locally

## Clone Repository

```bash id="q7w2mx"
git clone <repo-url>

cd ResumeEditor
```

---

## Create Virtual Environment

```bash id="s5r1zn"
python -m venv .venv
```

### macOS/Linux

```bash id="e3m7py"
source .venv/bin/activate
```

### Windows

```bash id="h9v4qd"
.venv\Scripts\activate
```

---

## Install Dependencies

```bash id="l1f9yt"
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create:

```text id="x2k7pr"
.env
```

Example:

```env id="j8c4sv"
DATABASE_URL=...
GEMMA_API_KEY=...
```

---

## Run Streamlit UI

```bash id="r6n3zx"
python -m streamlit run ui/app.py
```

---

# Example Workflow

1. Paste job description responsibilities
2. Add required skills
3. Select domain and YOE
4. Trigger semantic compilation pipeline
5. ResumeEditor:

   * synthesizes ATS semantic targets
   * retrieves grounded evidence
   * reranks supporting experience
   * rewrites technical bullets
   * compiles structured YAML IR
   * renders deterministic PDFs
6. Download ATS-optimized resume PDF

---

# Future Roadmap

* Vector database integration
* Multi-resume personalization
* Resume evaluation pipelines
* Recruiter fit scoring
* Semantic resume diffing
* Feedback-driven refinement loops
* Automatic cover letter generation
* Dockerized deployment
* Kubernetes orchestration
* CI/CD pipelines
* Agentic editing workflows

---

# Engineering Lessons Learned

Building ResumeEditor required solving several non-trivial systems problems:

* Graph state consistency across orchestration nodes
* Retrieval-grounded generation
* Semantic hallucination prevention
* Cross-service schema normalization
* Compiler-style orchestration design
* YAML IR generation
* Deterministic document rendering
* RenderCV schema adaptation
* Multi-stage semantic transformation pipelines

The project evolved from a simple prompt-based prototype into a modular semantic compilation platform with deterministic rendering guarantees.

---

# License

MIT License

---

# Final Notes

ResumeEditor is fundamentally an applied AI systems engineering project rather than a simple prompt-engineering wrapper.

The core focus of the system is:

* retrieval grounding
* semantic compilation
* orchestration architecture
* deterministic rendering
* structured generation
* engineering-quality ATS optimization

rather than unconstrained text generation.
