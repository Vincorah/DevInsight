from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Tag, Post


class Command(BaseCommand):
    help = 'Seed the blog database with sample categories, tags, and posts'

    def handle(self, *args, **options):
        self.stdout.write('Seeding blog data...')

        # Create superuser
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@devinsight.com', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Created admin user (admin / admin123)'))

        # Categories
        cats = {
            'technology': Category.objects.get_or_create(
                slug='technology',
                defaults={'name': 'Technology', 'description': 'Explore the latest in AI, software engineering, cybersecurity, and emerging technologies shaping the digital world.', 'icon': 'fas fa-microchip', 'color': '#00d4aa'}
            )[0],
            'health': Category.objects.get_or_create(
                slug='health-wellness',
                defaults={'name': 'Health & Wellness', 'description': 'Evidence-based insights on nutrition, mental health, fitness, and holistic approaches to living a healthier life.', 'icon': 'fas fa-heartbeat', 'color': '#f97066'}
            )[0],
            'research': Category.objects.get_or_create(
                slug='research-science',
                defaults={'name': 'Research & Science', 'description': 'Dive into groundbreaking scientific discoveries, academic research, and innovations pushing the boundaries of human knowledge.', 'icon': 'fas fa-flask', 'color': '#a78bfa'}
            )[0],
        }

        # Tags
        tag_names = ['AI', 'Python', 'Machine Learning', 'Cybersecurity', 'Nutrition', 'Mental Health', 'Fitness', 'Space', 'Biotech', 'Quantum Computing', 'Sleep', 'Neuroscience']
        tags = {}
        for name in tag_names:
            from django.utils.text import slugify
            tag, _ = Tag.objects.get_or_create(slug=slugify(name), defaults={'name': name})
            tags[name] = tag

        # Posts
        posts_data = [
            {
                'title': 'The Rise of AI Agents: How Autonomous Systems Are Reshaping Software',
                'slug': 'rise-of-ai-agents',
                'category': cats['technology'],
                'tags': ['AI', 'Machine Learning', 'Python'],
                'excerpt': 'AI agents are no longer science fiction. From code assistants to autonomous research tools, discover how agentic AI is transforming the software industry in 2026.',
                'content': '''Artificial intelligence has evolved far beyond simple chatbots and recommendation engines. In 2026, we are witnessing the rise of AI agents — autonomous systems capable of planning, reasoning, and executing complex multi-step tasks with minimal human intervention.

What Are AI Agents?

Unlike traditional AI models that respond to single prompts, AI agents operate with goals. They can break down complex objectives into sub-tasks, use tools, browse the web, write and execute code, and even collaborate with other agents. Think of them as digital workers that can reason about problems the way a junior developer or research assistant might.

The Architecture Behind Agents

Modern AI agents typically consist of several key components: a large language model as the reasoning core, a memory system for maintaining context across sessions, a tool-use framework that allows the agent to interact with external systems, and a planning module that decomposes tasks into actionable steps.

The most sophisticated agents use techniques like chain-of-thought reasoning, reflection loops where they evaluate their own outputs, and retrieval-augmented generation to ground their responses in factual data.

Real-World Applications

In software development, AI agents can now review pull requests, debug production issues, and even architect entire features. Companies report 30-40% productivity gains when developers pair with agentic coding assistants.

In research, agents are being used to survey literature, generate hypotheses, and design experiments. One pharmaceutical company recently credited an AI agent system with reducing their drug discovery timeline by 18 months.

Challenges and Risks

However, the rise of agents brings significant challenges. Reliability remains a concern — agents can confidently pursue incorrect solutions. Security is another worry, as agents with tool access could potentially be manipulated through prompt injection attacks.

The Future

As we move further into 2026, expect AI agents to become increasingly integrated into enterprise workflows. The key question is not whether agents will transform work, but how quickly organizations can adapt their processes to leverage them effectively.''',
                'is_featured': True,
                'views_count': 1247,
            },
            {
                'title': 'Zero-Trust Architecture: Building Security from the Ground Up',
                'slug': 'zero-trust-architecture',
                'category': cats['technology'],
                'tags': ['Cybersecurity'],
                'excerpt': 'Traditional perimeter-based security is dead. Learn how zero-trust architecture fundamentally rethinks how organizations protect their digital assets.',
                'content': '''The traditional castle-and-moat approach to cybersecurity — where everything inside the corporate network is trusted — has been thoroughly dismantled by remote work, cloud computing, and increasingly sophisticated attacks.

Zero-trust architecture operates on a simple principle: never trust, always verify. Every request, whether it comes from inside or outside the network, must be authenticated, authorized, and continuously validated.

Key principles include micro-segmentation, where the network is divided into small zones requiring separate authentication; least-privilege access, where users and systems only receive the minimum permissions needed; and continuous monitoring of all network traffic for anomalous behavior.

Organizations implementing zero-trust report an average 50% reduction in successful breach attempts. However, the transition requires significant investment in identity management, network segmentation, and security automation.

The journey to zero-trust is not a destination but a continuous process of improving security posture through better visibility, stronger authentication, and smarter access controls.''',
                'views_count': 834,
            },
            {
                'title': 'Python in 2026: What Every Developer Should Know',
                'slug': 'python-2026-guide',
                'category': cats['technology'],
                'tags': ['Python', 'AI'],
                'excerpt': 'Python continues to dominate. From the new JIT compiler to enhanced type checking, here is what is new and what matters for your career.',
                'content': '''Python remains the most popular programming language in the world in 2026, and for good reason. The ecosystem continues to evolve with features that make it faster, safer, and more versatile than ever.

The most significant change is the experimental JIT (Just-In-Time) compiler that has matured significantly. Benchmarks show 2-5x performance improvements for compute-heavy workloads, narrowing the gap with compiled languages.

Type checking has become increasingly important in large codebases. Tools like mypy and pyright have become standard in professional development workflows, catching bugs before they reach production.

The async ecosystem has stabilized beautifully. Libraries like FastAPI, combined with async database drivers and HTTP clients, make Python a genuine contender for high-performance web services.

For AI and data science, Python's dominance is unchallenged. PyTorch, JAX, and the emerging agent frameworks have solidified Python as the language of artificial intelligence.

If you are a developer in 2026, investing in Python is investing in your future.''',
                'views_count': 1102,
            },
            {
                'title': 'The Science of Sleep: Why 8 Hours Might Not Be Enough',
                'slug': 'science-of-sleep',
                'category': cats['health'],
                'tags': ['Sleep', 'Mental Health', 'Neuroscience'],
                'excerpt': 'New research reveals that sleep quality matters more than quantity. Discover the latest findings on circadian rhythms, deep sleep, and cognitive performance.',
                'content': '''We have all heard the recommendation: get eight hours of sleep per night. But groundbreaking research from the Global Sleep Institute suggests that this one-size-fits-all approach may be doing more harm than good.

Sleep Architecture Matters More Than Duration

Sleep is not a uniform state. Throughout the night, we cycle through distinct stages: light sleep (N1 and N2), deep sleep (N3), and REM sleep. Each stage serves different biological functions.

Deep sleep is when the body repairs tissues, strengthens the immune system, and consolidates declarative memories. REM sleep is critical for emotional regulation, creativity, and procedural memory.

The problem? Many people get eight hours of sleep but spend insufficient time in deep sleep and REM stages. Factors like alcohol consumption, blue light exposure, late-night eating, and stress can all reduce sleep quality while maintaining sleep duration.

The Chronotype Factor

Research shows that people have genetically determined chronotypes — their natural preference for when to sleep and wake. Forcing a natural night owl to adopt an early-bird schedule can reduce sleep quality by up to 30%, even if they spend the same number of hours in bed.

Practical Recommendations

Focus on sleep consistency — going to bed and waking up at the same time every day, even on weekends. Minimize screen exposure for 90 minutes before bed. Keep your bedroom cool (65-68°F is optimal). Consider tracking your sleep stages with a wearable device to understand your personal patterns.

The future of sleep science is personalized. What works for one person may not work for another, and the eight-hour recommendation is just a starting point.''',
                'is_featured': False,
                'views_count': 956,
            },
            {
                'title': 'Gut-Brain Connection: How Your Microbiome Affects Mental Health',
                'slug': 'gut-brain-connection',
                'category': cats['health'],
                'tags': ['Nutrition', 'Mental Health', 'Neuroscience'],
                'excerpt': 'Your gut is your second brain. Explore the fascinating research linking gut bacteria to mood, anxiety, and cognitive function.',
                'content': '''The human gut contains roughly 100 trillion microorganisms — collectively known as the gut microbiome. This vast ecosystem does far more than digest food. Emerging research reveals a profound two-way communication system between the gut and the brain, known as the gut-brain axis.

The Vagus Nerve Highway

The vagus nerve serves as a direct communication line between the gut and the brain. Gut bacteria produce neurotransmitters including serotonin (95% of the body's supply is made in the gut), dopamine, and GABA. These chemical messengers directly influence mood, anxiety levels, and cognitive function.

What the Research Shows

Studies have found that individuals with depression often have significantly different gut microbiome compositions compared to healthy controls. In clinical trials, specific probiotic strains have shown promise in reducing symptoms of anxiety and depression.

One landmark study found that transferring gut bacteria from anxious mice to calm mice caused the calm mice to develop anxious behaviors — and vice versa. This suggests the microbiome plays a causal role in mental health, not just a correlational one.

Feeding Your Mental Health

Dietary patterns that support gut health include consuming diverse plant-based foods (aim for 30 different plant foods per week), eating fermented foods like yogurt, kimchi, and kefir, and including prebiotic-rich foods like garlic, onions, and asparagus.

Conversely, highly processed foods, excessive sugar, and artificial sweeteners can disrupt the microbiome and may contribute to mood disorders.

The future of mental health treatment may include personalized probiotic prescriptions based on individual microbiome analysis.''',
                'views_count': 723,
            },
            {
                'title': 'HIIT vs Steady-State Cardio: What Science Actually Says',
                'slug': 'hiit-vs-steady-state-cardio',
                'category': cats['health'],
                'tags': ['Fitness', 'Mental Health'],
                'excerpt': 'The fitness world is divided between HIIT enthusiasts and steady-state advocates. We examine the research to find out which approach delivers better results.',
                'content': '''The debate between High-Intensity Interval Training (HIIT) and steady-state cardio has raged in fitness communities for years. Proponents of each approach make compelling claims, but what does the scientific evidence actually show?

What Is HIIT?

HIIT involves alternating between short bursts of intense exercise (80-95% of maximum heart rate) and recovery periods. A typical session might include 30 seconds of all-out sprinting followed by 60 seconds of walking, repeated for 15-25 minutes.

Steady-state cardio, by contrast, involves maintaining a moderate, consistent intensity (60-70% of maximum heart rate) for an extended period, typically 30-60 minutes.

The Evidence for HIIT

Research consistently shows HIIT is more time-efficient. A 2025 meta-analysis found that 15 minutes of HIIT produced comparable cardiovascular improvements to 45 minutes of moderate-intensity exercise. HIIT also excels at improving VO2 max, the gold standard measure of cardiovascular fitness.

Additionally, HIIT creates a greater afterburn effect (excess post-exercise oxygen consumption), meaning you continue burning calories at an elevated rate for hours after the workout.

The Case for Steady-State

However, steady-state cardio has its own advantages. It produces less cortisol, making it better for individuals already under high stress. It is easier to recover from, allowing for more frequent training sessions. And for fat oxidation during exercise, moderate-intensity work actually burns a higher percentage of calories from fat.

The Verdict

The best approach depends on your goals, fitness level, and lifestyle. For time-pressed individuals seeking cardiovascular improvements, HIIT is hard to beat. For those focused on recovery, stress management, or building an aerobic base, steady-state cardio remains valuable. Most experts recommend incorporating both into a weekly routine.''',
                'views_count': 612,
            },
            {
                'title': 'CRISPR 3.0: Gene Editing Enters a New Era of Precision',
                'slug': 'crispr-3-gene-editing',
                'category': cats['research'],
                'tags': ['Biotech', 'Neuroscience'],
                'excerpt': 'Third-generation CRISPR tools can now edit single DNA bases without cutting the double helix. This breakthrough could revolutionize medicine as we know it.',
                'content': '''Gene editing technology has taken another quantum leap forward. The latest generation of CRISPR tools — sometimes called CRISPR 3.0 — represents a fundamental shift from the original cut-and-paste approach to something far more precise: molecular surgery at the single-nucleotide level.

From Scissors to Pencils

The original CRISPR-Cas9 system worked like molecular scissors, cutting both strands of DNA at a target location. While revolutionary, this approach was imprecise — the cell's repair mechanisms could introduce errors, and off-target cuts posed safety concerns.

Base editors, developed in recent years, could change individual DNA letters without cutting the double helix. Now, prime editors and epigenetic editors have expanded the toolkit further, allowing researchers to insert, delete, or replace DNA sequences with unprecedented accuracy.

Medical Applications

The implications for medicine are staggering. Clinical trials are currently underway for CRISPR-based treatments for sickle cell disease, certain cancers, hereditary blindness, and high cholesterol. Early results have been remarkably promising.

A landmark trial showed that 94% of sickle cell patients treated with CRISPR-based therapy remained free of pain crises for over two years — compared to an average of seven crises per year before treatment.

Beyond Therapeutics

CRISPR 3.0 is not limited to human medicine. Agricultural applications include developing drought-resistant crops, reducing allergens in foods, and creating disease-resistant livestock. Environmental applications include engineering organisms that can break down plastic waste or capture carbon dioxide more efficiently.

Ethical Considerations

As the technology becomes more powerful and accessible, ethical questions intensify. The scientific community continues to debate the boundaries of germline editing — changes that would be inherited by future generations.

What is clear is that CRISPR 3.0 has moved gene editing from a promising research tool to a practical medical technology. The age of genetic medicine has truly begun.''',
                'is_featured': False,
                'views_count': 1089,
            },
            {
                'title': 'Quantum Computing in 2026: From Theory to Real-World Applications',
                'slug': 'quantum-computing-2026',
                'category': cats['research'],
                'tags': ['Quantum Computing', 'AI'],
                'excerpt': 'Quantum computers are finally solving problems classical machines cannot. From drug discovery to cryptography, here is where quantum advantage is becoming real.',
                'content': '''For decades, quantum computing existed primarily in the realm of theoretical physics and billion-dollar research labs. In 2026, we are finally seeing quantum computers transition from fascinating curiosities to practical tools solving real-world problems.

The Quantum Advantage Threshold

The key milestone is quantum advantage — the point where a quantum computer can solve a specific problem faster or better than the best classical computer. Several organizations have now demonstrated convincing quantum advantage for practical problems.

In materials science, quantum simulations of molecular interactions have identified promising candidates for room-temperature superconductors. In finance, quantum optimization algorithms are being used to manage portfolios with thousands of assets in real-time.

Current State of Hardware

The leading quantum computing platforms now offer processors with over 1,000 qubits, with error rates low enough for meaningful computation. IBM, Google, and several startups have demonstrated logical qubits — error-corrected quantum bits that can maintain coherence long enough for complex calculations.

The Cryptography Challenge

Perhaps the most discussed implication of quantum computing is its threat to current encryption standards. While a cryptographically relevant quantum computer is still several years away, organizations worldwide are already transitioning to post-quantum cryptographic algorithms.

What Developers Should Know

You do not need a physics PhD to leverage quantum computing. Cloud-based quantum computing platforms from major providers allow developers to experiment with quantum algorithms using Python-based frameworks. Hybrid classical-quantum approaches are becoming the standard paradigm.

The quantum revolution is not coming — it is here. The question is how quickly different industries will adapt to leverage this fundamentally new form of computation.''',
                'views_count': 892,
            },
            {
                'title': 'The Neuroscience of Creativity: What Brain Imaging Reveals',
                'slug': 'neuroscience-of-creativity',
                'category': cats['research'],
                'tags': ['Neuroscience', 'Mental Health'],
                'excerpt': 'Advanced brain imaging is unlocking the neural mechanisms behind creative thinking. The findings challenge everything we thought we knew about the creative brain.',
                'content': '''Creativity has long been considered one of the most mysterious aspects of human cognition. Is it a gift possessed by the few, or a skill that can be developed? Advanced neuroimaging techniques are finally providing answers — and they are surprising.

The Default Mode Network

One of the most significant discoveries is the role of the default mode network (DMN) — a set of brain regions that activate when we are not focused on external tasks. This network, once dismissed as mere neural noise, turns out to be the engine of creative thought.

When you are daydreaming, mind-wandering, or taking a shower, your DMN is making novel connections between seemingly unrelated concepts. This is why breakthrough ideas often come during moments of relaxation rather than intense concentration.

The Three-Network Model

Recent research reveals that creativity involves the coordinated activity of three brain networks: the default mode network for idea generation, the executive control network for evaluating and refining ideas, and the salience network for switching between the other two.

Highly creative individuals show stronger connectivity between these three networks. Importantly, this connectivity can be strengthened through practice and specific cognitive exercises.

Practical Implications

The neuroscience suggests several evidence-based strategies for enhancing creativity. First, build in unstructured thinking time — scheduled daydreaming, essentially. Second, expose yourself to diverse experiences and domains, as creativity often comes from connecting ideas across fields. Third, get adequate sleep, as REM sleep appears to be when the brain consolidates and reorganizes information in creative ways.

Physical exercise, particularly moderate aerobic activity, has been shown to enhance creative thinking for several hours afterward. Meditation practices that encourage open monitoring — awareness without judgment — also strengthen the neural networks involved in creativity.

The message from neuroscience is clear and democratic: creativity is not a fixed trait but a cognitive skill that can be developed through deliberate practice and the right environmental conditions.''',
                'views_count': 567,
            },
        ]

        for pd in posts_data:
            tag_names_list = pd.pop('tags', [])
            post, created = Post.objects.get_or_create(
                slug=pd['slug'],
                defaults={**pd, 'author': admin, 'status': 'published'}
            )
            if created:
                for tn in tag_names_list:
                    if tn in tags:
                        post.tags.add(tags[tn])
                self.stdout.write(f'  Created post: {post.title}')

        self.stdout.write(self.style.SUCCESS(f'Done! {Post.objects.count()} posts, {Category.objects.count()} categories, {Tag.objects.count()} tags.'))
