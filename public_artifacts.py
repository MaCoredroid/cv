"""Public research and engineering artifacts for the portfolio."""

GH = 'https://github.com/MaCoredroid/'
CI = 'https://macoredroid.github.io/collective-intelligence/'
FLY = 'https://macoredroid.github.io/Lumo_FlyWheel/'
SCALE_PAPER = 'https://labs.scale.com/papers/build-once-ask-many-how-a-small-model-beat-afrontier-model-at-1of-the-cost'
KEYNOTE = 'https://www.linkedin.com/feed/update/urn:li:activity:7518753778511196160/'
CRM = 'https://scale.com/blog/building-a-real-time-copilot-for-global-insurance-company'
SAFETY = 'https://scale.com/blog/hardening-nemotron-at-the-model-layer'
COLLABORATION = 'https://scale.com/blog/scale-partners-with-nvidia'
NVIDIA = 'https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/'
GTC = 'https://scale.com/blog/scale-at-gtc-dc'
OPD_TITLE = 'Disagreement and Transfer in On-Policy Distillation: Evidence from Code and Math'
OPD = 'https://arxiv.org/abs/2611.38593'
OPD_PDF = 'https://arxiv.org/pdf/2611.38593'
EDITS_TITLE = 'Behavioral Control and Capability Transfer with Closed-Form Weight Edits in Language Models'
EDITS = 'https://arxiv.org/abs/2612.45750'
EDITS_PDF = 'https://arxiv.org/pdf/2612.45750'
LUMOTREE = 'https://arxiv.org/abs/2609.23900'
LUMOTREE_PDF = 'https://arxiv.org/pdf/2609.23900'
GDN_PDF = GH + 'Lumo_FlyWheel/blob/main/papers/gdn-tree-scan-mlsys/main.pdf'
PR_SEARCH = 'https://github.com/search?q=is%3Apr+author%3Azhiyuanma-agents&type=pullrequests'

SCALE_ARTIFACTS = [
    ('Nemotron 3.5 Super VL: early-access enterprise post-training', COLLABORATION, 'Scale · team results'),
    ('Real-time insurance copilot: synthetic data, SFT and GSPO', CRM, 'Scale · technical article'),
    ('Hardening Nemotron at the Model Layer', SAFETY, 'Scale · safety post-training'),
    ('NVIDIA Nemotron launch announcement', NVIDIA, 'NVIDIA · partner announcement'),
    ('Jensen Huang keynote highlight', KEYNOTE, 'Scale · public video on LinkedIn'),
    ('Scale and NVIDIA Make Open Models Mission-Ready', GTC, 'Scale · GTC DC'),
    ('Build Once, Ask Many', SCALE_PAPER, 'Scale Labs · first-author paper'),
]

PR_ITEMS = [
    (4222, 'Chunk target log-probabilities without tensor parallelism — long-context OOM'),
    (4226, 'Configurable FSDP2 mixed-precision output dtype'),
    (4259, 'Merge LoRA refit weights through checkpoint wrappers'),
    (4223, 'Stream prompt groups from the native multi-turn collector'),
    (4224, 'FIFO target assignment for streamed prompt groups'),
    (4240, 'Routed-expert range checks and integer route correctness'),
    (4218, 'Validate generation log-probabilities instead of zero-filling'),
    (4229, 'Abort policy for generation log-probability validation'),
    (4220, 'Forward thinking-token budget to vLLM'),
    (4221, 'LLM-class usage context for the async engine'),
    (4225, 'Context-cost reward shaping for multi-turn rollouts'),
    (4227, 'CUDA memory-history snapshot on worker OOM'),
    (4423, 'Verify optimizer state restoration on resume'),
]
PR_ARTIFACTS = [(f'NeMo RL #{number} · {title}', f'https://github.com/NVIDIA-NeMo/RL/pull/{number}', 'Public pull request · closed') for number,title in PR_ITEMS]
PR_ARTIFACTS.insert(0, ('NeMo RL #5930 · Length-normalized sequence rollout correction', 'https://github.com/NVIDIA-NeMo/RL/pull/5930', 'Public pull request · see live review'))
PR_ARTIFACTS += [('Automodel #4120 · Restore TE FusedAdam optimizer state', 'https://github.com/NVIDIA-NeMo/Automodel/pull/4120', 'Public pull request · closed'), ('All public upstream PRs', PR_SEARCH, 'GitHub search · author zhiyuanma-agents')]

ESSAY_TITLES = [
    'The Harness Is Part of the Model',
    'The Wall, the Compile Tax, and the Oracle',
    'Climbing From Zero Without a Teacher',
    'Borrowing a Foothold: Distilling Simulated Annealing into a 9B Agent',
    'When the Reward Misses the Algorithm: Adding an LLM Judge to Verifiable RL',
    'Fork, Talk, Submit: Building and Training an Agent Team',
    'The Distance to a Teacher',
    'One Harness, Six Ways to Work',
    'What Did Distillation Buy?',
    'Where a 9B Agent Swarm Gets Stuck',
    'Demystifying On-Policy Distillation',
    'Teaching the Ending First',
    'What Can Small Weight Edits Teach a Model?',
]
CI_ARTIFACTS = [(EDITS_TITLE, EDITS, 'arXiv:2612.45750 · Sole-author preprint · Dec 2026'),
                ('Closed-form weight edits PDF', EDITS_PDF, 'arXiv · PDF'),
                (OPD_TITLE, OPD, 'arXiv:2611.38593 · Sole-author preprint · v2, Dec 2026'),
                ('On-policy distillation PDF', OPD_PDF, 'arXiv · PDF'),
                ('Collective intelligence source repository', GH+'collective-intelligence', 'GitHub · published research series')]
CI_ARTIFACTS += [(f'Part {i} · {title}', CI if i == 1 else CI+f'part-{i}/', 'Independent research essay') for i,title in enumerate(ESSAY_TITLES,1)]

FLY_ARTIFACTS = [
    ('LumoTree: Path-Parallel Speculative Verification for Hybrid Language Models', LUMOTREE, 'arXiv · sole-author preprint · v3, Oct 2026'),
    ('My design note on vLLM RFC #54080 · Tree verification and accepted state for GDN hybrids', 'https://github.com/vllm-project/vllm/issues/54080#issuecomment-5626620604', 'GitHub · discussion comment by MaCoredroid'),
    ('LumoTree paper PDF', LUMOTREE_PDF, 'arXiv · PDF'),
    ('Vol. I · Harness-coupled speculative decoding', FLY, 'Independent research essay'),
    ('Vol. II · The Gated-DeltaNet wall', FLY+'round-f.html', 'Independent research essay'),
    ('Vol. III · GDN Tree-Scan', FLY+'gdn-tree-scan.html', 'First-author systems preprint'),
    ('Vol. IV · Bit-exact prefix caching', FLY+'gdn-prefix-cache.html', 'Independent research essay'),
    ('Vol. V · Stateless tree speculative decoding', FLY+'stateless-tree.html', 'Independent research essay'),
    ('Vol. VI · One bit in the last place', FLY+'spine-reorder.html', 'Independent research essay'),
    ('Vol. VII · Keep or replay', FLY+'keep-or-replay.html', 'Independent research essay'),
    ('GDN Tree-Scan paper PDF', GDN_PDF, 'GitHub · paper PDF'),
    ('Lumo FlyWheel implementation', GH+'Lumo_FlyWheel', 'GitHub · research code'),
    ('GDN tree-scan kernel', GH+'Lumo_FlyWheel/blob/main/src/lumo_flywheel_serving/fr10_gdn_tree_kernel.py', 'GitHub · Triton implementation'),
    ('FlashAttention tree-bias patch', GH+'Lumo_FlyWheel/blob/main/scripts/fr13_patch_fa2_tree_bias.py', 'GitHub · kernel patch'),
    ('Device multidraft committer', GH+'Lumo_FlyWheel/blob/main/scripts/fr13_device_multidraft_kernel.py', 'GitHub · kernel'),
    ('vLLM GDN tree wiring patch', GH+'Lumo_FlyWheel/blob/main/scripts/fr10_phase4_patch_vllm_tree_gdn.py', 'GitHub · integration'),
    ('CNB-55 benchmark specification', GH+'Lumo_FlyWheel/blob/main/docs/codex-bench-spec-v2_3.md', 'GitHub · benchmark design'),
    ('CNB-55 benchmark blueprints', GH+'Lumo_FlyWheel/tree/main/benchmark_blueprints', 'GitHub · benchmark task families'),
    ('Lumo FlyWheel reports and measurements', GH+'Lumo_FlyWheel/tree/main/docs/reports', 'GitHub · reports'),
]
JLENS_ARTIFACTS = [
    ('Reading and Steering a Coding Agent', 'https://macoredroid.github.io/steering-a-coding-agent/', 'Independent research essay'),
    ('Steering a Coding Agent source', GH+'steering-a-coding-agent', 'GitHub · implementation and experiments'),
    ('Reproduction: quantized Jacobian lens', GH+'steering-a-coding-agent/blob/main/docs/JLENS_NVFP4_REPRODUCTION.md', 'GitHub · reproduction'),
    ('Experiment manifests and validation', GH+'steering-a-coding-agent/tree/main/validation', 'GitHub · validation artifacts'),
    ('Published experiment artifacts', GH+'steering-a-coding-agent/tree/main/artifacts', 'GitHub · artifact manifests'),
    ('Lumo J-Lens serving and evaluation', GH+'lumo_J_lens', 'GitHub · serving and evaluation code'),
]
PROJECT_ARTIFACTS = [
    ('LumoOmni open-source multimodal research', GH+'LumoOmni_opensource', 'GitHub · staged multimodal research'),
    ('AlphaPolicy', GH+'alphapolicy', 'GitHub · modeling and portfolio policy code'),
    ('AlphaPolicy original demo', 'https://ai.stock.lumorik.com/', 'Original project URL · availability unverified'),
    ('Lumorik AI Tutor', 'https://ai.tutor.lumorik.com/', 'Original project URL · availability unverified'),
    ('LawPorter', 'https://www.lawporter.com/', 'Public project website'),
    ('Lumo Forge', GH+'Lumo_Forge', 'GitHub · public research plan, RL for kernel optimization'),
    ('Qwen Diffusion Agentic Lab', GH+'qwen-diffusion-agentic', 'GitHub · exploratory research and scripts'),
    ('Lumo FlyWheel diffusion experiments', GH+'Lumo_FlyWheel-qwen-diffusion', 'GitHub · exploratory serving research'),
    ('What makes a local agent fast enough to use?', 'https://macoredroid.github.io/strata-local-inference/', 'Strata · public engineering note'),
    ('Strata local inference', GH+'strata-local-inference', 'GitHub · pinned deployment recipes'),
    ('Agent AdamW skill coach', GH+'skill-coach', 'GitHub · agent coaching skill'),
    ('Lumo Main Agent Skills', GH+'Lumo_MainAgent', 'GitHub · agent workflow skills'),
]

GROUPS = [
    ('scale', 'Model post-training & alignment', 'Official public papers and team evaluation results from Scale and NVIDIA.', SCALE_ARTIFACTS),
    ('upstream', 'Training systems contributions', 'I submit NeMo proposals as zhiyuanma-agents. Each pull request links to the code and review history.', PR_ARTIFACTS),
    ('training', 'Post-training & weight editing', 'Two preprints and a series of thirteen essays on coding models, distillation, reward design and agent behavior.', CI_ARTIFACTS),
    ('inference', 'Inference & GPU systems', 'LumoTree arXiv preprint, seven research volumes, implementation, kernels and benchmark artifacts.', FLY_ARTIFACTS),
    ('interpretability', 'Model interpretability & steering', 'Research essay, implementation, reproduction instructions and evaluation artifacts.', JLENS_ARTIFACTS),
    ('projects', 'Additional public ML engineering', 'Open-source projects, research plans and product websites.', PROJECT_ARTIFACTS),
]
