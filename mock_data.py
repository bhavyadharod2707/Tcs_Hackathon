"""
mock_data.py - Curated Mock Dataset for AI Pulse Newsletter Demo

Contains verified, high-quality sample tech updates categorized across 5 core
engineering domains. Used by app.py for fast, zero-dependency in-memory execution.
"""

TRUSTED_SOURCES = [
    "MIT Technology Review",
    "TechCrunch",
    "IEEE Spectrum",
    "TLDR Tech"
]

ARTICLES = [
    # -------------------------------------------------------------------------
    # AI/ML Articles (3 items)
    # -------------------------------------------------------------------------
    {
        "title": "Anthropic Releases Claude 3.5 Sonnet with Superior Coding Benchmarks",
        "source": "TechCrunch",
        "url": "https://techcrunch.com/2026/08/anthropic-claude-sonnet-coding-benchmark",
        "date": "2026-08-20",
        "field": "AI/ML",
        "keywords": ["LLM", "Code Generation", "Claude"],
        "extract": "Anthropic announced the release of Claude 3.5 Sonnet, demonstrating state-of-the-art results on standard software engineering and reasoning benchmarks. The model introduces visual artifact rendering and low-latency response generation for agentic workflows.",
        "why_it_matters": "Mastering LLM-assisted pair programming will directly accelerate how quickly student engineers can prototype, debug, and ship production software.",
        "reading_time": "3 min read"
    },
    {
        "title": "PyTorch 2.5 Adds Native FlashAttention-3 Kernel Support and Quantization Upgrades",
        "source": "TLDR Tech",
        "url": "https://news.ycombinator.com/item?id=39854120",
        "date": "2026-08-19",
        "field": "AI/ML",
        "keywords": ["PyTorch", "Deep Learning", "GPU Optimization"],
        "extract": "The PyTorch foundation has rolled out version 2.5 featuring deep integrations for FlashAttention-3 kernels on modern GPUs. The update provides massive throughput gains for long-context transformer fine-tuning without requiring custom C++ extensions.",
        "why_it_matters": "Understanding GPU memory optimization and attention mechanisms makes your ML model training faster, cheaper, and interview-ready.",
        "reading_time": "4 min read"
    },
    {
        "title": "MIT Researchers Develop Low-Power Small Language Models for On-Device Edge AI",
        "source": "MIT Technology Review",
        "url": "https://www.technologyreview.com/2026/08/18/mit-small-language-models-edge-ai",
        "date": "2026-08-18",
        "field": "AI/ML",
        "keywords": ["Edge AI", "SLM", "Hardware Efficiency"],
        "extract": "MIT researchers unveiled a novel structured pruning technique that enables 3-billion parameter models to execute smoothly on microcontrollers. This breakthrough allows high-precision text reasoning on battery-powered edge hardware without cloud connectivity.",
        "why_it_matters": "Edge AI is shifting industry demand toward engineers who know how to optimize and deploy compact models on constrained consumer devices.",
        "reading_time": "3 min read"
    },

    # -------------------------------------------------------------------------
    # Web Dev Articles (3 items)
    # -------------------------------------------------------------------------
    {
        "title": "Next.js 15 Introduces Async Request APIs and Incremental Static Regeneration Upgrades",
        "source": "TechCrunch",
        "url": "https://theverge.com/2026/08/nextjs-15-async-request-web-standards",
        "date": "2026-08-20",
        "field": "Web Dev",
        "keywords": ["Next.js", "React", "Server Components"],
        "extract": "Vercel has released Next.js 15 with fundamental changes to asynchronous request handling and enhanced Turbopack compilation speeds. The release standardizes server-side cookie and header parsing while cutting cold-start latency across edge functions.",
        "why_it_matters": "Full-stack web developer interviewers expect candidates to grasp React Server Components and modern asynchronous rendering paradigms.",
        "reading_time": "2 min read"
    },
    {
        "title": "CSS Anchor Positioning and View Transitions 2 Reach Broad Baseline Browser Support",
        "source": "TLDR Tech",
        "url": "https://github.blog/2026-08-css-anchor-positioning-view-transitions",
        "date": "2026-08-18",
        "field": "Web Dev",
        "keywords": ["CSS", "Browser APIs", "UI/UX"],
        "extract": "Major browser engines have reached interoperable baseline support for the CSS Anchor Positioning API and multi-page View Transitions. Frontend developers can now create fluid layout animations and tethered tooltips purely using native CSS declarations.",
        "why_it_matters": "Leveraging native browser APIs eliminates bulky JavaScript UI libraries, reducing bundle sizes and boosting page performance.",
        "reading_time": "3 min read"
    },
    {
        "title": "TypeScript 5.6 Stabilizes Disallowed Truthy Checks and Fast Build Diagnostics",
        "source": "IEEE Spectrum",
        "url": "https://news.ycombinator.com/item?id=39867412",
        "date": "2026-08-17",
        "field": "Web Dev",
        "keywords": ["TypeScript", "JavaScript", "Type Safety"],
        "extract": "The TypeScript team announced version 5.6, introducing strict compiler checks that flag syntactically valid yet logically flawed truthy evaluations. The release also improves incremental build performance by caching module resolution graphs.",
        "why_it_matters": "Writing bulletproof TypeScript code with strict compiler settings is standard practice in high-growth engineering teams.",
        "reading_time": "2 min read"
    },

    # -------------------------------------------------------------------------
    # Cybersecurity Articles (3 items)
    # -------------------------------------------------------------------------
    {
        "title": "GitHub Implements Mandatory Secret Scanning with Push Protection for All Public Repos",
        "source": "TLDR Tech",
        "url": "https://github.blog/2026-08-mandatory-secret-scanning-push-protection",
        "date": "2026-08-20",
        "field": "Cybersecurity",
        "keywords": ["DevSecOps", "Secret Scanning", "Application Security"],
        "extract": "GitHub announced that Push Protection is now enabled by default across all public repositories to prevent accidental API key leaks. The automated scanner detects over 200 token formats and blocks unauthorized commits before they reach remote repositories.",
        "why_it_matters": "Preventing credential leaks in Git history is a vital DevSecOps habit every junior engineer must practice before working on production teams.",
        "reading_time": "2 min read"
    },
    {
        "title": "New Side-Channel Vulnerability Discovered in Modern Speculative Execution Pipelines",
        "source": "TechCrunch",
        "url": "https://techcrunch.com/2026/08/speculative-execution-cpu-vulnerability",
        "date": "2026-08-19",
        "field": "Cybersecurity",
        "keywords": ["CPU Security", "Vulnerability", "Hardware"],
        "extract": "Security researchers identified a new microarchitectural vulnerability affecting speculative branch prediction engines in server CPUs. The flaw allows unprivileged virtual machines to infer kernel memory contents across multi-tenant cloud environments.",
        "why_it_matters": "Understanding hardware-level isolation and cloud security boundaries is essential for designing resilient backend architectures.",
        "reading_time": "4 min read"
    },
    {
        "title": "NIST Finalizes First Set of Post-Quantum Cryptography Encryption Standards",
        "source": "MIT Technology Review",
        "url": "https://www.technologyreview.com/2026/08/17/nist-post-quantum-cryptography-standards",
        "date": "2026-08-17",
        "field": "Cybersecurity",
        "keywords": ["Cryptography", "Quantum Security", "Encryption"],
        "extract": "The National Institute of Standards and Technology published its finalized post-quantum encryption algorithms, including ML-KEM and ML-DSA. Organizations worldwide are now transitioning their TLS encryption ciphers to resist quantum computer decryption attacks.",
        "why_it_matters": "Familiarity with post-quantum cryptography will be a critical differentiator as enterprises upgrade their security infrastructures.",
        "reading_time": "3 min read"
    },

    # -------------------------------------------------------------------------
    # Data Science Articles (3 items)
    # -------------------------------------------------------------------------
    {
        "title": "DuckDB Releases Version 1.1 with Distributed Query Execution and Parquet Acceleration",
        "source": "IEEE Spectrum",
        "url": "https://news.ycombinator.com/item?id=39878231",
        "date": "2026-08-20",
        "field": "Data Science",
        "keywords": ["DuckDB", "SQL", "Data Analytics"],
        "extract": "DuckDB 1.1 introduces vector execution optimizations for analytical queries directly over nested Parquet files and cloud object storage. The engine allows data scientists to run complex aggregations on gigabyte-scale datasets without launching Spark clusters.",
        "why_it_matters": "In-process analytical SQL engines like DuckDB enable fast local data exploration without expensive cloud infrastructure overhead.",
        "reading_time": "3 min read"
    },
    {
        "title": "Polars 1.5 Benchmark Shows 10x Speedup Over Traditional Pandas on Big Data Workloads",
        "source": "TechCrunch",
        "url": "https://techcrunch.com/2026/08/polars-rust-dataframe-pandas-benchmark",
        "date": "2026-08-19",
        "field": "Data Science",
        "keywords": ["Polars", "Pandas", "Rust DataFrames"],
        "extract": "The Rust-powered Polars DataFrame library released version 1.5, featuring streaming memory execution for datasets larger than RAM. Independent benchmarks show drastic speed and memory efficiency improvements compared to legacy single-threaded dataframes.",
        "why_it_matters": "Modern data engineering pipelines increasingly demand high-throughput Rust and Arrow-backed libraries like Polars.",
        "reading_time": "3 min read"
    },
    {
        "title": "Apache Iceberg and Open Table Formats Become Standard for Enterprise AI Lakehouses",
        "source": "MIT Technology Review",
        "url": "https://theverge.com/2026/08/apache-iceberg-data-lakehouse-standard",
        "date": "2026-08-16",
        "field": "Data Science",
        "keywords": ["Apache Iceberg", "Lakehouse", "Data Engineering"],
        "extract": "Major cloud vendors have converged on Apache Iceberg as the preferred open table format for enterprise data lakehouses. Iceberg enables ACID transactions, schema evolution, and time-travel querying across petabyte-scale training datasets.",
        "why_it_matters": "Understanding modern table formats and lakehouse architectures gives data engineers a competitive edge in enterprise AI roles.",
        "reading_time": "2 min read"
    },

    # -------------------------------------------------------------------------
    # General Tech Articles (3 items)
    # -------------------------------------------------------------------------
    {
        "title": "Open Source Maintainers Adopt New Security Attestations via Sigstore and OpenSSF",
        "source": "IEEE Spectrum",
        "url": "https://github.blog/2026-08-openssf-sigstore-software-supply-chain",
        "date": "2026-08-20",
        "field": "General Tech",
        "keywords": ["Open Source", "Software Supply Chain", "DevOps"],
        "extract": "The Open Source Security Foundation has rolled out cryptographic artifact signing across major package registries including npm and PyPI. Developers can now verify the authenticity and build provenance of open source dependencies before installing them.",
        "why_it_matters": "Securing the open source software supply chain is now a top-tier operational priority for top software engineering teams.",
        "reading_time": "2 min read"
    },
    {
        "title": "The Rise of Specialized Silicon: Why Cloud Giants Are Designing Custom AI Accelerators",
        "source": "MIT Technology Review",
        "url": "https://www.technologyreview.com/2026/08/custom-silicon-tpu-trainium-cloud-ai",
        "date": "2026-08-19",
        "field": "General Tech",
        "keywords": ["Custom Silicon", "Semiconductors", "Cloud Infrastructure"],
        "extract": "Leading cloud providers are accelerating development of in-house TPUs and ASICs to bypass commercial GPU shortages and reduce energy footprint. Custom silicon architecture allows hyper-scale datacenters to double efficiency for specific matrix math calculations.",
        "why_it_matters": "Grasping how hardware accelerators interface with cloud computing software prepares you for next-generation systems engineering.",
        "reading_time": "4 min read"
    },
    {
        "title": "EU AI Act Enforcement Begins: What Software Developers Need to Know About Compliance",
        "source": "IEEE Spectrum",
        "url": "https://theverge.com/2026/08/eu-ai-act-compliance-software-developers-guide",
        "date": "2026-08-18",
        "field": "General Tech",
        "keywords": ["AI Regulation", "Ethics", "Software Policy"],
        "extract": "The European Union's landmark artificial intelligence regulation has entered its initial enforcement phase, categorizing AI systems by risk level. Software teams building high-risk predictive applications must now comply with transparency and documentation standards.",
        "why_it_matters": "Navigating AI compliance and ethical guardrails will soon be as standard for software engineers as GDPR privacy laws.",
        "reading_time": "3 min read"
    }
]
