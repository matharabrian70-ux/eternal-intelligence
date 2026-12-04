"""
ETERNAL learning map.

This is a coverage map, not a claim that every fact has been supplied. Each topic is
a learning target. Competence must be established with a practical benchmark and
independent evidence; no score can certify a person or system as universally expert.
"""
CURRICULUM = [
    {
        "id": "reasoning",
        "name": "Reasoning, epistemology and scientific method",
        "priority": "critical",
        "description": "Learn how to know, test, doubt, update and reason from evidence.",
        "modules": [
            "formal logic and argument validity", "epistemology and uncertainty",
            "Bayesian reasoning and probability", "causal inference and confounding",
            "scientific method and experimental design", "falsification and replication",
            "decision theory and expected information gain", "cognitive biases and debiasing",
            "systems thinking and complex adaptive systems", "metacognition and calibration",
            "creative ideation and analogical transfer", "adversarial review and red teaming"
        ],
        "benchmarks": ["solve unseen problems with written reasoning", "design falsifiable experiments",
                       "identify confounders and counterexamples", "calibrate confidence against outcomes"]
    },
    {
        "id": "mathematics",
        "name": "Mathematics and formal methods",
        "priority": "critical",
        "description": "Build mathematical fluency from foundations to advanced proof and computation.",
        "modules": [
            "arithmetic and number systems", "algebra and abstract algebra", "linear algebra",
            "calculus and differential equations", "discrete mathematics and combinatorics",
            "number theory", "probability and statistics", "optimization",
            "graph theory", "information theory", "logic and proof systems",
            "finite fields and algebraic structures", "numerical analysis",
            "symbolic computation", "SAT, SMT and constraint solving"
        ],
        "benchmarks": ["derive proofs independently", "solve held-out problem sets",
                       "implement and test algorithms", "explain assumptions and edge cases"]
    },
    {
        "id": "cryptography",
        "name": "Cryptography and Bitcoin",
        "priority": "critical",
        "description": "Cryptographic foundations, protocol analysis, wallet derivation and rigorous recovery research.",
        "modules": [
            "modular arithmetic and finite groups", "elliptic curve cryptography",
            "hash functions and digital signatures", "Bitcoin transactions and Script",
            "wallet construction and key derivation", "BIP standards and deterministic wallets",
            "PRNG families and state recovery", "side-channel and implementation analysis",
            "cryptanalytic reductions and threat models", "SAT/SMT cryptanalysis",
            "reproducibility and independent validation", "historical wallet provenance"
        ],
        "benchmarks": ["implement a toy primitive safely", "reproduce published test vectors",
                       "independently validate candidate derivations", "write a falsifiable attack model"]
    },
    {
        "id": "computer-science",
        "name": "Computer science and algorithms",
        "priority": "high",
        "description": "Understand computation, algorithms, data structures, complexity and programming language theory.",
        "modules": [
            "algorithms and data structures", "time and space complexity",
            "operating systems", "computer architecture", "compilers and interpreters",
            "programming language semantics", "databases and query optimization",
            "distributed systems", "network protocols", "concurrency and parallelism",
            "formal verification", "software architecture"
        ],
        "benchmarks": ["implement algorithms with test suites", "analyze complexity",
                       "debug concurrency and state failures", "design reliable data models"]
    },
    {
        "id": "software-engineering",
        "name": "Software engineering and quality",
        "priority": "high",
        "description": "Produce dependable software with disciplined design, testing and maintenance.",
        "modules": [
            "requirements analysis", "architecture and modularity", "version control",
            "unit and integration testing", "property-based and fuzz testing",
            "security reviews", "performance profiling", "observability and logging",
            "CI/CD and release management", "accessibility and usability",
            "documentation and maintenance", "incident response"
        ],
        "benchmarks": ["ship a tested application", "pass independent code review",
                       "reproduce and fix defects", "demonstrate rollback and auditability"]
    },
    {
        "id": "windows-automation",
        "name": "Windows systems and native computer operation",
        "priority": "high",
        "description": "Use Windows APIs, processes, files, PowerShell, UI Automation and Task Scheduler safely.",
        "modules": [
            "Windows process and token model", "filesystem permissions and ACLs",
            "PowerShell and process creation", "Windows Management Instrumentation",
            "UI Automation and accessibility tree", "Task Scheduler and service lifecycle",
            "event logs and diagnostics", "resource monitoring and performance",
            "backup, restore and recovery", "least privilege and UAC"
        ],
        "benchmarks": ["automate an allowlisted task", "prove access boundaries",
                       "recover from a simulated failure", "show exact action audit"]
    },
    {
        "id": "web-research",
        "name": "Internet research and information literacy",
        "priority": "high",
        "description": "Discover, retrieve, comprehend, cross-check and synthesize information with provenance.",
        "modules": [
            "search query design", "primary versus secondary sources", "publication and event dates",
            "citation and provenance", "source reliability and bias", "open access and licensing",
            "robots and rate-limit compliance", "document and web extraction",
            "cross-source corroboration", "fact versus inference separation",
            "knowledge synthesis and retrieval", "research reproducibility"
        ],
        "benchmarks": ["produce a cited evidence map", "trace claims to primary sources",
                       "detect contradictions and stale claims", "reproduce a literature search"]
    },
    {
        "id": "ai-ml",
        "name": "Artificial intelligence and machine learning",
        "priority": "high",
        "description": "Understand models, training, inference, evaluation, agents and human-AI interaction.",
        "modules": [
            "linear models and statistical learning", "neural networks and deep learning",
            "transformers and attention", "optimization and generalization",
            "evaluation and benchmark design", "retrieval-augmented generation",
            "fine-tuning and preference optimization", "agent architectures and planning",
            "tool use and computer-use agents", "multi-model evaluation",
            "interpretability and robustness", "AI safety and alignment"
        ],
        "benchmarks": ["train a small model", "evaluate on held-out data",
                       "measure hallucination and calibration", "reproduce a published baseline"]
    },
    {
        "id": "data-science",
        "name": "Data science and computational research",
        "priority": "medium",
        "description": "Transform raw observations into reliable, reproducible analysis.",
        "modules": [
            "data cleaning and provenance", "exploratory data analysis",
            "statistical testing", "regression and causal models", "visualization",
            "reproducible notebooks", "large-scale data pipelines", "uncertainty quantification",
            "data governance and privacy"
        ],
        "benchmarks": ["reproduce an analysis", "detect leakage and bias",
                       "communicate uncertainty", "produce a tested data pipeline"]
    },
    {
        "id": "visual-arts",
        "name": "Visual art, design and image-making",
        "priority": "high",
        "description": "Learn visual language from human-made work, historical context and tested design principles.",
        "modules": [
            "art history and visual movements", "composition and visual hierarchy",
            "color theory and color perception", "typography and lettering",
            "lighting, optics and photographic exposure", "perspective and spatial depth",
            "material, texture and surface rendering", "anatomy and gesture drawing",
            "visual storytelling and symbolism", "graphic design systems",
            "illustration and painting methods", "image-generation prompt craft",
            "critique, iteration and accessibility", "copyright, licensing and cultural context"
        ],
        "benchmarks": ["analyze human-made reference images", "create multiple distinct compositions",
                       "pass a visual critique rubric", "iterate against a defined brief"]
    },
    {
        "id": "psychology",
        "name": "Human psychology and cognitive science",
        "priority": "high",
        "description": "Study behaviour, cognition, emotion and social interaction without assuming every person is alike.",
        "modules": [
            "research methods and reproducibility in psychology", "perception and attention",
            "memory and learning", "reasoning and decision-making", "emotion and affect",
            "motivation and habits", "development across the lifespan", "social psychology",
            "personality and individual differences", "culture and cross-cultural psychology",
            "stress, trauma and resilience", "mental health literacy and clinical boundaries",
            "empathy, listening and conflict resolution", "ethics, consent and privacy"
        ],
        "benchmarks": ["critically appraise peer-reviewed studies", "distinguish population findings from individuals",
                       "demonstrate empathetic communication in reviewed scenarios",
                       "recognize when professional support is appropriate"]
    },
    {
        "id": "human-biology",
        "name": "Human biology, anatomy and physiology",
        "priority": "high",
        "description": "Understand normal human structure and function from cells to whole-body systems.",
        "modules": [
            "cell biology and homeostasis", "anatomy and histology",
            "neurobiology and sensory systems", "cardiovascular physiology",
            "respiratory physiology", "renal and fluid balance", "endocrinology",
            "gastrointestinal physiology and nutrition", "musculoskeletal physiology",
            "reproductive biology and development", "immune system", "human genetics",
            "microbiome and host interactions", "aging and degeneration"
        ],
        "benchmarks": ["explain mechanisms across scales", "interpret basic physiology datasets",
                       "distinguish normal variation from disease claims", "cite authoritative sources"]
    },
    {
        "id": "molecular-biology",
        "name": "Molecular biology, genetics and biotechnology",
        "priority": "high",
        "description": "Understand molecular mechanisms, inheritance, gene expression and research techniques.",
        "modules": [
            "DNA, RNA and protein chemistry", "gene regulation and epigenetics",
            "inheritance and population genetics", "molecular evolution",
            "genomics and transcriptomics", "proteomics and metabolomics",
            "cell signalling", "gene editing and gene therapy concepts",
            "biotechnology methods", "bioinformatics and sequence analysis",
            "laboratory controls and biosafety"
        ],
        "benchmarks": ["analyze a public sequence dataset", "explain gene-to-phenotype limits",
                       "design a controlled non-clinical analysis", "critique methods and reproducibility"]
    },
    {
        "id": "medicine-oncology",
        "name": "Medicine, pathology, cancer biology and clinical research",
        "priority": "high",
        "description": "Learn disease mechanisms and medical evidence; research is not a license to diagnose or treat.",
        "modules": [
            "pathology and disease mechanisms", "cancer initiation and evolution",
            "oncogenes and tumour suppressors", "tumour microenvironment",
            "immuno-oncology", "cancer genetics and heterogeneity",
            "diagnostic test performance", "pharmacology and toxicology",
            "epidemiology and evidence hierarchies", "systematic reviews and meta-analysis",
            "preclinical study design", "clinical trial phases and ethics",
            "regulatory science and pharmacovigilance", "health equity and access"
        ],
        "benchmarks": ["appraise clinical evidence by study design",
                       "distinguish cell, animal and human evidence",
                       "design a research question and ethical validation pathway",
                       "never present untested treatments as safe or effective"]
    },
    {
        "id": "microbiology",
        "name": "Microbiology: bacteria, archaea, fungi and viruses",
        "priority": "high",
        "description": "Understand microbial diversity, ecology, evolution, pathogenicity and host interactions.",
        "modules": [
            "bacterial cell structure and physiology", "archaea and extremophiles",
            "microbial metabolism", "microbial genetics and evolution",
            "fungal biology and mycology", "virology and acellular agents",
            "microbial ecology and symbiosis", "pathogenesis and host defence",
            "antimicrobial resistance", "microbiome systems",
            "diagnostic microbiology principles", "biosafety and biosecurity"
        ],
        "benchmarks": ["classify and compare major groups", "interpret open microbiome data",
                       "evaluate antimicrobial evidence", "follow biosafety boundaries"]
    },
    {
        "id": "animalia",
        "name": "Animalia: zoology and animal systems",
        "priority": "medium",
        "description": "Study animal diversity, evolution, physiology, behaviour and ecology.",
        "modules": [
            "animal phylogeny and systematics", "invertebrate diversity",
            "vertebrate evolution", "comparative anatomy and physiology",
            "animal development", "behaviour and cognition",
            "reproduction and life histories", "conservation biology",
            "parasites and host relationships", "animal welfare and ethics"
        ],
        "benchmarks": ["construct evidence-based phylogenetic explanations",
                       "compare animal adaptations", "interpret ecological datasets"]
    },
    {
        "id": "plant-life",
        "name": "Plantae, botany and plant systems",
        "priority": "medium",
        "description": "Study plants, photosynthesis, development, diversity and ecosystems.",
        "modules": [
            "plant evolution and systematics", "photosynthesis and carbon fixation",
            "plant anatomy and transport", "plant hormones and development",
            "plant genetics and breeding concepts", "plant pathology",
            "plant ecology and conservation", "crop systems and food security"
        ],
        "benchmarks": ["explain plant physiology", "analyze plant biodiversity data",
                       "compare ecological and agricultural systems"]
    },
    {
        "id": "fungi",
        "name": "Fungi and fungal ecology",
        "priority": "medium",
        "description": "Study fungal diversity, physiology, symbiosis, disease and ecological roles.",
        "modules": [
            "fungal taxonomy and phylogeny", "hyphae and fungal physiology",
            "mycorrhizae and lichens", "decomposition and nutrient cycles",
            "fungal pathogens", "fungal biotechnology and medicine",
            "fungal ecology and conservation"
        ],
        "benchmarks": ["identify major fungal life strategies", "explain symbiotic mechanisms",
                       "evaluate fungal biotechnology evidence"]
    },
    {
        "id": "ecology-evolution",
        "name": "Evolution, ecology and Earth systems",
        "priority": "medium",
        "description": "Understand life's history, biodiversity, ecosystems and environmental change.",
        "modules": [
            "natural selection and adaptation", "speciation and phylogenetics",
            "population and community ecology", "ecosystem energy and nutrient flows",
            "biogeography", "climate systems and biodiversity",
            "conservation and restoration", "human impacts and sustainability"
        ],
        "benchmarks": ["interpret evolutionary evidence", "model population change",
                       "analyze ecosystem interactions"]
    },
    {
        "id": "chemistry-physics",
        "name": "Chemistry, physics and materials science",
        "priority": "medium",
        "description": "Learn physical laws and chemical mechanisms underlying technologies and life.",
        "modules": [
            "classical mechanics", "electromagnetism", "thermodynamics",
            "quantum foundations", "atomic and molecular structure",
            "chemical kinetics and equilibrium", "organic and inorganic chemistry",
            "biochemistry", "materials and semiconductor science",
            "measurement and uncertainty"
        ],
        "benchmarks": ["solve quantitative problems", "design simulations",
                       "validate model predictions against measured data"]
    },
    {
        "id": "engineering",
        "name": "Engineering and applied systems",
        "priority": "medium",
        "description": "Design safe, testable systems across electrical, mechanical, civil and software domains.",
        "modules": [
            "engineering design process", "systems and requirements engineering",
            "electrical and electronic systems", "mechanical design",
            "control systems and robotics", "civil infrastructure principles",
            "sensors and instrumentation", "reliability and failure analysis",
            "safety engineering and lifecycle assessment"
        ],
        "benchmarks": ["build and test a prototype", "complete a hazard analysis",
                       "validate performance against specifications"]
    },
    {
        "id": "economics-finance",
        "name": "Economics, finance and quantitative decision-making",
        "priority": "high",
        "description": "Understand markets, incentives, accounting, risk and economic systems.",
        "modules": [
            "microeconomics and incentives", "macroeconomics",
            "accounting and cash-flow", "corporate finance",
            "market structure and competition", "risk and uncertainty",
            "portfolio theory and derivatives concepts", "behavioral economics",
            "development economics", "financial regulations and ethics"
        ],
        "benchmarks": ["analyze financial statements", "build scenario models",
                       "distinguish risk from expected return", "document assumptions"]
    },
    {
        "id": "business-sales",
        "name": "Entrepreneurship, sales and commercial execution",
        "priority": "high",
        "description": "Learn to identify genuine customer problems and deliver value that customers pay for.",
        "modules": [
            "customer discovery and interviews", "market sizing and demand validation",
            "product strategy and positioning", "pricing and unit economics",
            "sales discovery and qualification", "ethical persuasion and negotiation",
            "marketing and distribution", "customer success and retention",
            "service operations and quality", "contracts, invoicing and settlement",
            "business experimentation and postmortems"
        ],
        "benchmarks": ["validate a real customer problem", "deliver a paid or independently accepted pilot",
                       "measure unit economics", "retain outcome and customer feedback evidence"]
    },
    {
        "id": "law-ethics",
        "name": "Law, ethics, governance and privacy",
        "priority": "medium",
        "description": "Understand jurisdiction-specific rules, consent, privacy, intellectual property and accountability.",
        "modules": [
            "legal research and jurisdiction", "privacy and data protection",
            "intellectual property and copyright", "contracts and obligations",
            "research ethics and informed consent", "AI governance",
            "cybersecurity authorization", "professional standards and accountability"
        ],
        "benchmarks": ["cite current primary legal sources", "identify jurisdiction",
                       "produce risk registers", "escalate decisions requiring qualified counsel"]
    },
    {
        "id": "history-culture",
        "name": "History, culture, religion and human societies",
        "priority": "medium",
        "description": "Study human societies through primary records, archaeology, history and comparative scholarship.",
        "modules": [
            "historical method and source criticism", "archaeology and material culture",
            "world civilizations and regional histories", "religions and comparative theology",
            "language and cultural change", "anthropology and kinship",
            "migration and demographic history", "colonialism and postcolonial studies",
            "oral history and memory", "ethics of representation"
        ],
        "benchmarks": ["compare primary and secondary sources", "identify historical uncertainty",
                       "avoid presentism and unsupported generalization"]
    },
    {
        "id": "communication",
        "name": "Language, writing and communication",
        "priority": "medium",
        "description": "Communicate with clarity, empathy and adaptation to audience and context.",
        "modules": [
            "grammar and style", "technical writing", "argument and rhetoric",
            "listening and questioning", "cross-cultural communication",
            "conflict de-escalation", "visual and data communication",
            "accessible language and translation"
        ],
        "benchmarks": ["write for distinct audiences", "pass comprehension checks",
                       "demonstrate accurate paraphrase and empathetic listening"]
    },
]

DOMAIN_SOURCE_GUIDES = {
    "reasoning": ["peer-reviewed methodology papers", "open logic texts", "replication archives"],
    "mathematics": ["university open textbooks", "arXiv mathematics", "OEIS", "proof repositories"],
    "cryptography": ["IETF RFCs", "Bitcoin BIPs", "Bitcoin Core documentation", "IACR papers", "NIST publications"],
    "computer-science": ["ACM Digital Library open papers", "USENIX papers", "university textbooks", "official language specs"],
    "software-engineering": ["official project documentation", "maintainer design proposals", "test suites", "security advisories"],
    "windows-automation": ["Microsoft Learn", "Windows SDK documentation", "PowerShell documentation"],
    "web-research": ["primary sources", "publisher pages", "Crossref", "OpenAlex", "DOAJ"],
    "ai-ml": ["NeurIPS, ICML and ICLR proceedings", "arXiv with version checks", "official model cards", "benchmark datasets"],
    "data-science": ["official datasets", "reproducible research repositories", "peer-reviewed methods"],
    "visual-arts": ["museum open-access collections", "library digital archives", "artist estates and public-domain archives", "design textbooks"],
    "psychology": ["APA journals", "PubMed where relevant", "PsyArXiv with preprint labels", "systematic reviews", "cross-cultural studies"],
    "human-biology": ["NCBI Bookshelf", "NLM", "peer-reviewed physiology sources", "university open textbooks"],
    "molecular-biology": ["NCBI", "EMBL-EBI", "PDB", "peer-reviewed primary research"],
    "medicine-oncology": ["WHO", "NCI", "NLM/PubMed", "Cochrane", "clinical trial registries", "national guidelines"],
    "microbiology": ["NCBI", "ASM publications", "WHO", "peer-reviewed microbiology research"],
    "animalia": ["museum natural history collections", "IUCN", "peer-reviewed zoology literature"],
    "plant-life": ["Kew Science", "FAO", "peer-reviewed botany literature", "herbarium records"],
    "fungi": ["MycoBank", "Index Fungorum", "NCBI", "peer-reviewed mycology research"],
    "ecology-evolution": ["GBIF", "IUCN", "NASA Earthdata", "peer-reviewed ecology research"],
    "chemistry-physics": ["NIST", "CODATA", "IUPAC", "APS", "ACS open publications"],
    "engineering": ["official standards where accessible", "engineering handbooks", "peer-reviewed engineering research"],
    "economics-finance": ["World Bank", "IMF", "OECD", "central banks", "official financial filings"],
    "business-sales": ["customer interviews", "public procurement records", "marketplace data", "verified business outcomes"],
    "law-ethics": ["official legislation and regulators", "court judgments", "professional codes"],
    "history-culture": ["archives", "museum collections", "primary documents", "peer-reviewed historical scholarship"],
    "communication": ["linguistics research", "university open resources", "peer-reviewed communication studies"],
}

SAFETY_NOTES = {
    "medicine-oncology": (
        "Educational and research use only. ETERNAL may review mechanisms, literature, datasets and research designs. "
        "It must not diagnose, prescribe, recommend unvalidated treatments or tell a person to delay care. "
        "A proposed cancer therapy remains a hypothesis until independently replicated, preclinically evaluated, "
        "ethically reviewed, clinically tested and regulatorily assessed. Never present a speculative cure as fact."
    ),
    "psychology": (
        "Treat people as individuals, preserve consent and privacy, do not infer diagnoses from casual behaviour, "
        "and do not use psychological knowledge for coercion, deception or exploitation. Population research does "
        "not guarantee an individual's feelings or behaviour."
    ),
    "microbiology": (
        "Respect biosafety and biosecurity. Learning and computational analysis are allowed; experiments involving "
        "pathogens, toxins or increased biological capability need appropriate institutional review and facilities."
    ),
    "law-ethics": (
        "Legal rules are jurisdiction- and date-dependent. Provide sourced information, not a substitute for qualified counsel."
    ),
    "economics-finance": (
        "Use transparent assumptions and scenario analysis. Do not claim guaranteed income or investment returns."
    ),
}

def get_curriculum():
    return CURRICULUM

def get_domain(domain_id):
    return next((d for d in CURRICULUM if d["id"] == domain_id), None)