#!/usr/bin/env python3
"""Generate the Waythrough topic pages into public/topics/, plus long-form guides from scripts/guides/ into public/guides/, and public/sitemap.xml.

Edit the TOPICS data below, then run:  python3 scripts/build_topics.py
Shared look and behaviour come from public/waythrough.css and public/waythrough.js.
"""
from html import escape
import json
from pathlib import Path

SITE = "https://waythrough.ocxly.org"
PUBLIC = Path(__file__).resolve().parent.parent / "public"
OUT = PUBLIC / "topics"

TOPICS = [
    {
        "slug": "mind-and-learning",
        "anchor": "mind",
        "title": "Mind and learning",
        "short": "Mind & learning",
        "description": "Tools and approaches for ADHD, autism, dyslexia and other ways of thinking and learning.",
        "intro": [
            "ADHD, autism, dyslexia, dyspraxia and other neurodivergent experiences can shape attention, learning, sensory needs and executive functioning: the skills used to plan, start, switch and finish tasks.",
            "None of this is a measure of intelligence or effort. Many barriers come from environments built around one way of thinking. The right tool changes the task to fit you, rather than asking you to change to fit the task.",
        ],
        "involves": [
            ("Starting and switching", "Getting going on a task, or moving from one activity to another, may take more effort or a clear cue."),
            ("Reading and writing", "Dense text, small print or spelling can slow things down, even when understanding is strong."),
            ("Sensory load", "Noise, light, textures or busy spaces can be draining, distracting or painful."),
            ("Time and planning", "Estimating how long things take, or holding many steps in mind at once, can be harder."),
            ("Working memory", "Holding instructions, numbers or a train of thought in mind while doing something else can be harder, so things slip away mid-task."),
            ("Focus that varies", "Attention may drift on dull tasks yet lock in deeply on interesting ones. Both are part of how some brains work, not a choice."),
            ("Coordination", "Handwriting, typing, tying laces or sport may take more effort, especially with dyspraxia (developmental coordination disorder)."),
            ("Energy and burnout", "Masking, sensory load and constant adjustment can be exhausting, and running on empty for too long can lead to burnout."),
        ],
        "tools": [
            ("Already on many devices", [
                "Text-to-speech to listen to web pages, documents and messages (often called Spoken Content, Select to Speak or Read Aloud).",
                "Dictation and speech-to-text to capture ideas without typing.",
                "Focus modes and notification controls to quiet interruptions on your terms.",
                "Reader views that strip clutter from web pages, with adjustable font, spacing and colors.",
                "Immersive Reader and similar modes that read text aloud while highlighting it, with line focus and adjustable spacing.",
                "Location-based reminders that fire when you arrive at or leave a place.",
            ]),
            ("Low-tech and everyday", [
                "Visual checklists, sticky notes or a whiteboard for steps you can see at a glance.",
                "Noise-reducing headphones, ear defenders or sunglasses for sensory comfort.",
                "Body doubling: working alongside someone, in person or online, for gentle structure.",
                "Colored overlays or tinted paper, if they feel more comfortable to read from.",
                "An analog clock in each room to make time visible.",
                "A \"launch pad\" by the door for keys, wallet, phone and bag.",
            ]),
            ("Specialist options", [
                "Mind-mapping and visual planning software for organizing ideas.",
                "Dyslexia-friendly reading and writing tools with word prediction and spell support.",
                "Augmentative and alternative communication (AAC) for times when speaking is hard or not possible.",
                "Visual timers that show time passing, used only if they reduce pressure rather than add it.",
                "Word prediction and grammar tools designed for dyslexic writers.",
                "ADHD coaching or assistive technology training to set up systems that fit you.",
            ]),
            ("At school and work", [
                "Written instructions and to-do lists, which the Job Accommodation Network lists as common ADHD accommodations.",
                "A quieter workspace, noise-cancelling headphones or white noise.",
                "Extra time in exams, a reader or scribe, or a separate room.",
                "Calculators, number lines and extra time for number tasks if you have dyscalculia.",
            ]),
        ],
        "check": [
            "Does it reduce effort, or add another thing to manage?",
            "Can you turn off streaks, badges, alerts and sounds you don't want?",
            "Does it work across the devices you already use?",
            "Is there a free trial, and is it easy to cancel?",
            "Does it work offline, or with a paper backup?",
            "Is your data private, and can you export it if you switch?",
            "Will it still work for you on a tired or overloaded day?",
        ],
        "steps": [
            ("Notice the sticking point", "Pick one moment that regularly takes more energy than it should: starting emails, reading long documents, leaving the house on time."),
            ("Try one adjustment", "Turn on text-to-speech, set up a single visual checklist, or try dictation for one week."),
            ("Keep what helps", "If it adds pressure or noise, drop it. A tool that works on some days and not others is still a valid tool."),
        ],
        "helpers": [
            ("Occupational therapist", "Can help with routines, sensory needs and practical strategies at home, study or work."),
            ("Specialist teacher or assessor", "Can identify learning differences and recommend reading, writing or exam support."),
            ("Peer communities", "Groups led by neurodivergent people often share the most practical, lived-in tips."),
            ("GP or primary care doctor", "Usually the first step for a referral to an ADHD or autism assessment, and can check other causes."),
            ("Psychiatrist or ADHD clinic", "Diagnoses ADHD and starts and monitors medicine, if you choose it."),
            ("Employer or college disability service", "Arranges reasonable adjustments such as written instructions, quiet space or extra exam time."),
        ],
        "note": "Diagnosis can open doors to support, but you don't need a label to try a tool that helps. Individual experiences vary widely.",
        "facts": [
            ("The NHS says dyslexia does not affect intelligence, and that an educational psychologist or specialist teacher, not a doctor, usually carries out a dyslexia assessment.", "NHS: Dyslexia", "https://www.nhs.uk/conditions/dyslexia/"),
            ("The World Health Organization estimates that about 1 in 127 people were autistic in 2021, and notes that autistic people often have co-occurring conditions such as epilepsy, anxiety, depression and ADHD.", "WHO: Autism fact sheet", "https://www.who.int/news-room/fact-sheets/detail/autism-spectrum-disorders"),
            ("The NHS notes that ADHD may be recognized less often in women, partly because inattentive symptoms can be harder to spot than hyperactive ones.", "NHS: ADHD in adults", "https://www.nhs.uk/conditions/adhd-adults/"),
            ("The British Dyslexia Association estimates that around 6% of people have dyscalculia, a specific learning difficulty affecting understanding and processing of numbers.", "British Dyslexia Association: Dyscalculia briefing", "https://cdn.bdadyslexia.org.uk/uploads/documents/Dyscalculia-Briefing-Note-May-2025.pdf"),
            ("The National Autistic Society links masking, trying to appear non-autistic, to exhaustion, burnout and late or missed diagnosis.", "National Autistic Society: Masking", "https://www.autism.org.uk/advice-and-guidance/behaviour/masking"),
        ],
        "faq": [
            ("Do I need a diagnosis to get help?", "Not to try tools: everything on this page works without one. Some support, such as ADHD medicine, exam arrangements or funded equipment, may need an assessment. Many employers and colleges will discuss adjustments before a diagnosis."),
            ("Can adults be diagnosed?", "Yes. Many people are diagnosed as adults, often after a child's diagnosis or a period of burnout. In the UK, a GP can refer you; elsewhere, ask your doctor or a psychologist."),
            ("Is it possible to have more than one condition?", "Yes, and it's common. ADHD, autism, dyslexia, dyspraxia and dyscalculia often overlap, and the NHS and WHO note links with anxiety and depression too."),
            ("Is a focus timer or productivity app a good idea?", "Only if it reduces pressure. Many people find streaks, badges and alarms stressful. A simple visible clock or a list on paper may work better."),
            ("What is body doubling?", "Working alongside another person, in person or online, while you each do your own task. Many people find it helps them start and keep going, though research is still limited."),
            ("Should I tell my employer or school?", "It's your choice. Telling them can unlock reasonable adjustments, and you can share only what's needed. Our work and education guides explain your rights."),
            ("What's the difference between dyslexia and dyscalculia?", "Dyslexia mainly affects reading and writing; dyscalculia mainly affects understanding numbers. Some people have both."),
            ("What helps with burnout?", "Reducing demands, more rest, time without masking, and planning within your energy limits. The National Autistic Society suggests energy accounting. Talk to a doctor if it doesn't lift."),
            ("Can medicine help ADHD?", "For some people, yes. The NHS says ADHD medicines must be started and monitored by a specialist. Medicine is a personal choice, and many people combine it with tools, adjustments and support."),
            ("Is there free reading and writing software?", "Yes. Text-to-speech, dictation, reader views and spelling tools are built into most phones, tablets and computers at no extra cost."),
            ("How can I explain my needs to others?", "Keep it practical: say what helps rather than describing a diagnosis, such as \"I work best with written instructions\" or \"Please send me the agenda in advance.\""),
        ],
    },
    {
        "slug": "memory-and-neurology",
        "anchor": "memory",
        "title": "Memory and neurological needs",
        "short": "Memory & neurology",
        "description": "External prompts, routines and tools for brain injury, memory changes and neurological conditions.",
        "intro": [
            "Brain injury, stroke, dementia, epilepsy and other neurological conditions can affect memory, concentration, sequencing and processing speed. Changes can be steady, gradual or vary from day to day.",
            "External supports put information somewhere outside your head where you can return to it. That isn't a shortcut or a failure. It frees energy for the things you care about.",
        ],
        "involves": [
            ("Remembering plans", "Appointments, conversations or where something was put may be harder to recall."),
            ("Following a sequence", "Multi-step tasks, like cooking or getting ready, may need prompts along the way."),
            ("Processing speed", "Taking in new information can take longer, especially when tired or rushed."),
            ("Fatigue", "Thinking can be tiring after a brain injury. Mental energy may run out sooner than expected."),
            ("Word-finding", "Names or the right word may be on the tip of your tongue. After a stroke or brain injury, this can be part of aphasia."),
            ("Orientation", "Knowing the day, date or where you are can be harder, especially in unfamiliar places or at night."),
            ("Seizures", "Epilepsy can cause seizures that interrupt awareness, and memory gaps or tiredness afterwards."),
            ("Changes over time", "Some conditions improve with rehabilitation, some are stable, and some progress, so tools may need updating."),
        ],
        "tools": [
            ("Already on many devices", [
                "A single shared calendar with alerts, so plans live in one place.",
                "Voice assistants for quick reminders: \"remind me at 3pm to call the pharmacy\".",
                "Simplified home screens or modes with fewer, larger options (for example Assistive Access on Apple devices).",
                "Photo albums labelled with names, places and dates.",
                "Location sharing with people you trust, for an agreed time, if getting lost is a worry.",
                "Live captions or call transcription so you can reread conversations.",
            ]),
            ("Low-tech and everyday", [
                "A wall calendar or whiteboard in a spot you pass every day.",
                "A notebook kept in the same place, for notes from calls and appointments.",
                "Labelled cupboards and drawers, using words or pictures.",
                "A daily routine card showing the usual order of the day.",
                "A large clock that shows the day, date and time, as the NHS suggests for people with dementia.",
                "Step-by-step cards for routines like making a drink, kept where the task happens.",
            ]),
            ("Specialist options", [
                "Step-by-step prompting apps that guide routines with words, photos or audio.",
                "Automatic pill dispensers that unlock doses at set times.",
                "Locator tags for keys, wallets and bags.",
                "Seizure-alert devices, chosen with advice from your neurology team.",
                "Door sensors or sensor lights that switch on as you pass, including at night.",
                "Personal alarms or watches that call for help, with a clear response plan.",
            ]),
            ("Planning and safety", [
                "A medicines list in your wallet and phone, updated whenever anything changes.",
                "An ID card with your name, condition and an emergency contact.",
                "A lasting power of attorney (England and Wales) or advance directive (US), made while you can still decide.",
                "A seizure or symptom diary to share with your clinicians.",
            ]),
        ],
        "check": [
            "Is it simple enough to use on a tired or difficult day?",
            "Who else, if anyone, can see or change your reminders and information?",
            "What happens if the battery dies or the internet drops?",
            "Can a trusted person help set it up and keep it updated, if you want that?",
            "Does it still work if you forget it exists, such as an automatic light or alarm?",
            "Have you talked openly with family about any tracking or monitoring?",
            "Is there a non-electronic backup for the most important information?",
        ],
        "steps": [
            ("Choose one anchor", "Pick one place for plans, such as a phone calendar or a wall calendar, and use only that."),
            ("Add one prompt", "Set a reminder for a single daily task that matters, with a clear label saying what to do."),
            ("Review weekly", "Once a week, check what worked and what was missed. Adjust the prompt, not yourself."),
        ],
        "helpers": [
            ("Neuropsychologist", "Can assess memory and thinking, and suggest strategies matched to your strengths."),
            ("Occupational therapist", "Can help adapt routines, set up prompts and make the home easier to navigate."),
            ("Pharmacist", "Can advise on medication timing and organizers, and check reminders match your prescription."),
            ("Speech and language therapist", "Helps with aphasia and other communication changes after stroke or brain injury."),
            ("Memory service or neurology nurse", "Gives diagnosis, follow-up and practical advice for dementia, epilepsy, MS and Parkinson's."),
            ("Carers' support services", "Offer breaks, advice and groups for family members and friends who help."),
        ],
        "note": "Reminders can fail or be dismissed, and they do not confirm that a dose was taken. They are not a substitute for clinical advice.",
        "facts": [
            ("The NHS FAST test for stroke: Face drooping, Arm weakness, Speech problems, Time to call 999. Call even if symptoms stop.", "NHS: Stroke symptoms", "https://www.nhs.uk/conditions/stroke/symptoms/"),
            ("The CDC advises calling 911 if a seizure lasts longer than 5 minutes, another follows soon after, or it is someone's first seizure.", "CDC: First aid for seizures", "https://www.cdc.gov/epilepsy/first-aid-for-seizures/index.html"),
            ("The World Health Organization estimates 57 million people were living with dementia worldwide in 2021, and says dementia is not an inevitable part of ageing.", "WHO: Dementia fact sheet", "https://www.who.int/news-room/fact-sheets/detail/dementia"),
            ("Headway says fatigue is one of the most common effects of brain injury, and that you can't push your way through it.", "Headway: Fatigue", "https://www.headway.org.uk/about-brain-injury/individuals/effects-of-brain-injury/fatigue/"),
            ("The Alzheimer's Association says six in 10 people living with dementia will wander at least once.", "Alzheimer's Association: Wandering", "https://www.alz.org/help-support/caregiving/stages-behaviors/wandering"),
        ],
        "faq": [
            ("Is forgetfulness just part of getting older?", "Some changes are common with age, but the WHO says dementia is not an inevitable part of ageing. If memory changes worry you or others, talk to a doctor."),
            ("How do I choose between a paper and a phone calendar?", "Choose the one you will check every day. Paper is visible and never runs out of battery; a phone can send alerts. Many people use one main system with a simple backup."),
            ("Can someone else see or edit my reminders?", "Only if you share them. Shared calendars can help, but decide together who can see and who can change things."),
            ("What should I do if someone has a seizure?", "Stay with them, move hard objects away, turn them on their side if lying down, and time the seizure. Don't hold them down or put anything in their mouth. See the guide for when to call an ambulance."),
            ("Is it safe to keep driving?", "It depends on the condition and the person. In the UK you must tell the DVLA about conditions that affect driving; in the US, rules are set by each state. Ask your doctor."),
            ("What is a lasting power of attorney?", "In England and Wales, a legal document that lets you choose who can make decisions for you if you can't. You must make it while you have mental capacity, and it must be registered."),
            ("How can I manage mental fatigue?", "Keep a fatigue diary, spread demanding tasks out, rest before you're exhausted, and do one thing at a time. See the guide's section on pacing."),
            ("How do I support a family member without taking over?", "Do things with them rather than for them, set up prompts together, and agree openly on any monitoring. Look after your own health too."),
            ("Do medication reminders prove a dose was taken?", "No. Reminders can be dismissed or missed. Pill organizers that show empty compartments, or a log, give a better check. Never double up a dose without advice."),
            ("What is the Herbert Protocol?", "A UK police scheme where families record key details about a person with dementia in advance, so police can act quickly if they go missing."),
            ("What if my memory is affected by a medicine?", "Tell your doctor or pharmacist. They can review your medicines; don't stop or change them yourself."),
        ],
    },
    {
        "slug": "vision",
        "anchor": "vision",
        "title": "Vision",
        "short": "Vision",
        "description": "Screen readers, magnification, braille and other tools for blind and low-vision people.",
        "intro": [
            "Blindness and low vision cover a wide range of experiences: central or peripheral vision loss, blurred vision, light sensitivity, difficulty with contrast, or no light perception at all. Many people's vision changes over time or with lighting and fatigue.",
            "Information can be spoken, enlarged, made more distinct, or read through touch. Good access offers choices rather than assuming everyone uses sight in the same way.",
        ],
        "involves": [
            ("Reading", "Print, screens, labels and signs may need to be larger, higher contrast, spoken or in braille."),
            ("Getting around", "Steps, kerbs, obstacles and unfamiliar places may need different cues."),
            ("Light and glare", "Bright light, dim rooms or reflections can make a big difference to what's visible."),
            ("Recognizing things", "Faces, colors, money or packaging may be identified through other means."),
            ("Screens and apps", "Small text, low contrast and buttons without labels can make devices hard to use without the right settings."),
            ("Cooking and daily tasks", "Measuring, reading dials and checking food may need tactile, talking or high-contrast tools."),
            ("Medicines and labels", "Small print on medicines and packaging can be hard or impossible to read safely."),
            ("Changing vision", "Sight can change gradually or suddenly, so the tools that work may change over time."),
        ],
        "tools": [
            ("Already on many devices", [
                "Screen readers: VoiceOver (Apple), TalkBack (Android) and Narrator (Windows).",
                "Zoom, magnifier and larger text settings.",
                "Dark mode, color filters, increased contrast and reduced transparency.",
                "Camera-based magnifier apps for reading menus, labels and post.",
                "Free NVDA screen reader for Windows, and ChromeVox on Chromebooks.",
                "Screen curtain or similar privacy settings that blank the display while you use a screen reader.",
            ]),
            ("Low-tech and everyday", [
                "Good task lighting and anti-glare filters or tinted glasses.",
                "Tactile bump dots and high-contrast tape on appliances and steps.",
                "Bold-lined paper and thick black pens.",
                "A white cane or guide dog, with orientation and mobility training.",
                "Liquid level indicators that beep when a cup is nearly full.",
                "Contrasting plates, cups and chopping boards.",
            ]),
            ("Specialist options", [
                "Refreshable braille displays that work with phones and computers.",
                "Desktop video magnifiers (CCTVs) for reading print and handwriting.",
                "OCR and AI description apps that read printed text or describe scenes.",
                "Talking devices such as scales, thermometers and labelling systems.",
                "Talking label systems that let you record a note onto a sticker.",
                "Free currency readers through the US Currency Reader Program.",
            ]),
            ("Free books and information", [
                "US: the National Library Service lends braille and talking books free, by mail or download.",
                "UK: RNIB's Talking Books service is free, with over 34,000 titles.",
                "Ask banks, doctors and councils for letters in large print, braille, audio or accessible digital formats.",
                "The Marrakesh Treaty lets accessible books cross borders between countries that have joined.",
            ]),
        ],
        "check": [
            "Does it work with the screen reader or magnifier you already use?",
            "Can you set it up independently, or will you need help the first time?",
            "Is there training available, especially for braille or screen readers?",
            "How does it perform in the lighting where you'll actually use it?",
            "Does the app work fully with VoiceOver, TalkBack or NVDA, not just partly?",
            "Can you get support or repairs locally?",
            "If it uses AI, how will you double-check results that matter?",
        ],
        "steps": [
            ("Explore display settings", "Try text size, bold text, contrast and zoom on the device you use most."),
            ("Learn a few gestures", "If you're trying a screen reader, practice a handful of gestures in a quiet moment. Built-in tutorials can help."),
            ("Adjust one space", "Improve lighting or add tactile markers to one area you use daily, such as the kitchen."),
        ],
        "helpers": [
            ("Rehabilitation or vision support worker", "Can teach daily-living skills and recommend equipment."),
            ("Orientation and mobility specialist", "Can teach safe travel with a cane or other aids."),
            ("Optometrist or low-vision clinic", "Can assess vision and prescribe magnifiers and other optical aids."),
            ("Assistive technology trainer", "Teaches screen readers, magnifiers, braille displays and apps."),
            ("Guide dog and mobility organizations", "Assess for guide dogs and offer mobility training and support."),
            ("Sight loss charities", "Run helplines, peer groups and emotional support; RNIB's helpline in the UK is 0303 123 9999."),
        ],
        "note": "AI descriptions and OCR can be wrong. Do not use them as your sole navigation or safety guide.",
        "facts": [
            ("The World Health Organization estimates at least 2.2 billion people have a near or distance vision impairment, and at least 1 billion of these cases could have been prevented or are yet to be addressed.", "WHO: Blindness and vision impairment", "https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment"),
            ("The NHS advises going to A&E or calling 999 if you suddenly can't see from one or both eyes.", "NHS: Vision loss", "https://www.nhs.uk/conditions/vision-loss/"),
            ("US Social Security treats you as blind if your vision can't be corrected to better than 20/200 in your better eye, or your visual field is 20 degrees or less.", "SSA: If you are blind or have low vision", "https://www.ssa.gov/pubs/EN-05-10052.pdf"),
            ("Under the ADA, a service animal is a dog individually trained to do work or perform tasks for a person with a disability; staff may ask only two questions.", "ADA.gov: Service animals", "https://www.ada.gov/resources/service-animals-2010-requirements/"),
            ("In the UK, a red band on any type of cane shows the user also has hearing loss.", "Guide Dogs UK: What type of cane do I need?", "https://www.guidedogs.org.uk/getting-support/information-and-advice/life-skills/getting-around-safely/what-type-of-cane-do-i-need/"),
        ],
        "faq": [
            ("Which screen reader should I start with?", "The one already on your device: VoiceOver on Apple, TalkBack on Android, Narrator on Windows. NVDA is a free alternative for Windows. Use the built-in tutorial."),
            ("Is it too late to learn braille?", "No. People learn braille at any age. Many use it for labels and short notes even if they read longer texts by audio."),
            ("Are AI description apps reliable?", "They are very useful, but they can be confidently wrong. Double-check anything important, such as medicine labels, and never rely on them alone to cross roads."),
            ("Should I register as sight impaired?", "In the UK, the NHS says registering helps you access local low vision services and apply for benefits. It's your choice."),
            ("What's the difference between a long cane and a symbol cane?", "A long cane is swept in front to detect obstacles and needs training. A symbol cane mainly tells others you have sight loss."),
            ("How do I recognize money?", "In the UK, polymer £10, £20 and £50 notes have raised dots and different sizes. In the US, free currency readers and the EyeNote app can identify notes."),
            ("I'm seeing things that aren't there. What is happening?", "People who lose a lot of sight can develop Charles Bonnet syndrome. The NHS says it isn't a mental health problem. Tell your doctor, especially if it upsets you."),
            ("How can I help someone with sight loss?", "Ask before helping, introduce yourself, describe what's around, offer your arm rather than grabbing theirs, and never move or touch a guide dog or cane without asking."),
            ("Can I get books in braille or audio for free?", "Yes. In the US, the National Library Service lends braille and talking books free. In the UK, RNIB's Talking Books service is free."),
            ("What is a low vision clinic?", "A service that assesses how you use your remaining sight and prescribes magnifiers, lighting and other aids. Ask your optometrist or doctor for a referral."),
            ("Can I still work with sight loss?", "Yes. Screen readers, magnifiers and accessible documents are common workplace adjustments. In the UK, Access to Work can help pay for equipment and support."),
        ],
    },
    {
        "slug": "hearing",
        "anchor": "hearing",
        "title": "Hearing",
        "short": "Hearing",
        "description": "Captions, sign language, visual alerts and hearing technology for Deaf and hard-of-hearing people.",
        "intro": [
            "Deaf and hard-of-hearing people have varied languages, identities and preferences. Some use a sign language as their first language and identify as culturally Deaf. Others lose hearing later in life, use hearing technology, lipread, or combine approaches.",
            "Access might mean sign language, written information, captions, sound support, or a combination. The person gets to choose what works for them.",
        ],
        "involves": [
            ("Conversations", "Group talk, background noise, masks and phone calls can make following speech hard."),
            ("Alerts", "Doorbells, alarms, timers and announcements may be missed if they rely on sound."),
            ("Media and events", "Videos, films, lectures and meetings may need captions or interpretation."),
            ("Listening fatigue", "Concentrating to follow speech can be tiring over a long day."),
            ("Tinnitus", "Ringing, buzzing or hissing that doesn't come from outside can affect sleep, focus and mood."),
            ("Sound sensitivity", "Some everyday sounds may feel too loud or painful, even with hearing loss."),
            ("Health appointments", "Spoken-only phone booking, name calling in waiting rooms and masks can shut people out."),
            ("Language and identity", "Deaf people who sign may need information in their first language, not just captions in a second one."),
        ],
        "tools": [
            ("Already on many devices", [
                "Live captions for calls, videos and audio (Live Caption on Android, Live Captions on Apple devices and Windows).",
                "Sound recognition that alerts you to alarms, doorbells or a baby crying.",
                "Flash or vibration for notifications.",
                "Video calls for sign-language conversations, and text-based messaging.",
                "Volume limits and headphone alerts that warn when listening is loud enough to harm hearing.",
                "Live transcription apps for in-person conversations.",
            ]),
            ("Low-tech and everyday", [
                "Choosing seats with a clear view of faces and away from noise.",
                "Asking speakers to face you, rephrase rather than repeat, and share notes.",
                "A notepad or phone notes app for quick written exchanges.",
                "Agreeing simple signs or gestures with family and friends.",
                "A notepad or whiteboard for key words, times and addresses.",
                "Filtered earplugs for concerts and loud places.",
            ]),
            ("Specialist options", [
                "Hearing aids and cochlear implants, with individual professional support.",
                "Hearing loops and personal FM or Bluetooth microphones.",
                "Vibrating or flashing alarm clocks, smoke alarms and doorbells.",
                "Professional sign-language interpreters and live human captioning (CART).",
                "Over-the-counter hearing aids in the US for adults with perceived mild to moderate hearing loss.",
                "Speech-to-text reporters, lipspeakers and deafblind interpreters.",
            ]),
            ("Communication access", [
                "Ask health services to record your communication needs; in England, the NHS Accessible Information Standard requires them to.",
                "Book qualified sign language interpreters early and send materials in advance.",
                "Relay services for phone calls, and emergency text services where available.",
                "Lipreading classes to learn skills and tactics.",
            ]),
        ],
        "check": [
            "Does it connect to your hearing aids, implant or phone?",
            "How accurate are the captions in the accents and settings you'll use them in?",
            "Will it alert you while you're asleep, if that matters for safety?",
            "Can you book qualified interpreters, and who pays for them in that setting?",
            "Have you had a proper hearing test, not just an online check?",
            "If you're buying hearing aids, is there a trial period and aftercare?",
            "Is the solution something you can use in noisy places, not just at home?",
        ],
        "steps": [
            ("Turn on captions", "Enable live captions on one device and try them on a video or call."),
            ("Set visual alerts", "Switch on flash or vibration for notifications, and sound recognition if available."),
            ("Share one request", "Tell one person or workplace what helps most: facing you, captions on, or an interpreter."),
        ],
        "helpers": [
            ("Audiologist", "Can test hearing and fit and adjust hearing aids or other devices."),
            ("Deaf-led organizations", "Can connect you with sign-language classes, community and advocacy."),
            ("Interpreting and captioning services", "Can provide qualified interpreters and human captioners for events and appointments."),
            ("ENT doctor", "Investigates ear conditions and urgent problems such as sudden hearing loss."),
            ("Hearing therapist or lipreading teacher", "Teaches communication tactics, lipreading and ways to cope with tinnitus."),
            ("Deaf organizations and clubs", "Offer community, sign language events and advocacy."),
        ],
        "note": "Automatic captions can miss words and meaning. They do not replace requested sign-language access or a qualified interpreter.",
        "facts": [
            ("The World Health Organization estimates over 5% of the world's population, about 430 million people, need rehabilitation for disabling hearing loss, rising to over 700 million by 2050.", "WHO: Deafness and hearing loss", "https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss"),
            ("The NHS advises an urgent GP appointment or NHS 111 for sudden hearing loss, as it may need to be treated quickly.", "NHS: Hearing loss", "https://www.nhs.uk/conditions/hearing-loss/"),
            ("The WHO says you can listen at 80 dB for up to 40 hours a week safely, but only about 4 hours a week at 90 dB.", "WHO: Safe listening", "https://who.int/news-room/questions-and-answers/item/deafness-and-hearing-loss-safe-listening"),
            ("The British Sign Language Act 2022 recognizes BSL as a language of Great Britain in its own right.", "legislation.gov.uk: British Sign Language Act 2022", "https://www.legislation.gov.uk/ukpga/2022/34"),
            ("In the US, over-the-counter hearing aids have been allowed since October 17, 2022, for adults 18 and older with perceived mild to moderate hearing loss.", "FDA: OTC hearing aids", "https://www.fda.gov/medical-devices/hearing-aids/otc-hearing-aids-what-you-should-know"),
        ],
        "faq": [
            ("Should I say deaf, Deaf or hard of hearing?", "Ask the person. Many culturally Deaf people who use sign language write Deaf with a capital D. Others prefer hard of hearing or person with hearing loss."),
            ("How do I know if I need a hearing test?", "If you often ask people to repeat themselves, turn the TV up, or struggle in noisy places, get tested. Some UK pharmacies and opticians offer free tests."),
            ("Are over-the-counter hearing aids right for me?", "In the US, they're for adults with perceived mild to moderate loss. The FDA says to see a professional instead if you have ear pain, sudden changes, dizziness or loss in only one ear."),
            ("What helps with tinnitus?", "The NHS suggests avoiding total silence, relaxation and good sleep habits. CBT, tinnitus counseling and hearing aids can help. See a GP if it's constant or getting worse."),
            ("What should I do about sudden hearing loss?", "Get urgent medical help the same day. In the UK, the NHS advises an urgent GP appointment or NHS 111."),
            ("Can a business make me bring my own interpreter?", "In the US, the ADA says covered entities generally can't require you to bring someone to interpret, with narrow exceptions such as emergencies."),
            ("How can I protect my hearing?", "The WHO suggests keeping device volume at or below 60%, using noise-cancelling headphones, wearing earplugs in loud places and taking listening breaks."),
            ("Where can I find the technology guide?", "Our companion guide, How to overcome hearing barriers with technology, covers captions, relay, hearing aids, implants and visual alerts in detail."),
        ],
    },
    {
        "slug": "communication",
        "anchor": "communication",
        "title": "Speech and communication",
        "short": "Communication",
        "description": "AAC, text-to-speech and other ways to communicate for people with aphasia, dysarthria or who are nonspeaking.",
        "intro": [
            "Aphasia can affect understanding or finding words; dysarthria can affect the clarity of speech. Some people are nonspeaking all or some of the time, including some autistic people, people with cerebral palsy or motor neurone disease (MND/ALS), and others.",
            "Communication differences do not indicate intelligence. Allow time, address the person directly, and respect their chosen method.",
        ],
        "involves": [
            ("Finding words", "Knowing what you want to say but struggling to get the words out, or to understand others."),
            ("Being understood", "Speech that others find hard to follow, especially on the phone or in noise."),
            ("Time pressure", "Conversations that move faster than you can respond."),
            ("Changing needs", "Speech that varies with fatigue, stress or a progressive condition."),
            ("Phone calls", "Calls remove gestures, writing and time to prepare, so they are often the hardest situation."),
            ("Being interrupted", "Others finishing sentences, talking over or guessing can make communication harder, not easier."),
            ("Fluctuating speech", "Speech may be possible at some times and not others, depending on stress, fatigue or health."),
            ("Being taken seriously", "People may wrongly assume that a speech difference means a difference in understanding."),
        ],
        "tools": [
            ("Already on many devices", [
                "Text-to-speech apps for typing and speaking messages aloud.",
                "Saved phrases and keyboard shortcuts for things you say often.",
                "Voice banking or personal voice features that create a synthetic voice from recordings of your own.",
                "Messaging and video calls with live captions for the other person.",
                "Live Speech on Apple devices to type and have your words spoken in calls and in person.",
                "Personal Voice on recent Apple devices to create a synthesized voice that sounds like you.",
            ]),
            ("Low-tech and everyday", [
                "Communication boards with letters, words, symbols or photos.",
                "A pen and pad, or a card explaining how best to communicate with you.",
                "Yes/no cards and pointing to choices.",
                "Agreeing signals with family and close friends.",
                "A card explaining how you communicate, such as \"I have aphasia. Please give me time.\"",
                "Pen and paper, or a wipe-clean board, always within reach.",
            ]),
            ("Specialist options", [
                "Dedicated AAC apps and devices with symbol or text vocabularies.",
                "Eye-gaze access for selecting words by looking at them.",
                "Switches that let a small movement select from a scanning menu.",
                "Message banking: recording your own phrases to use later.",
                "Voice banking and message banking before speech changes, for example with motor neurone disease or before a laryngectomy.",
                "Speech-to-Speech relay in the US, reached by dialing 711.",
            ]),
            ("For communication partners", [
                "Wait, without finishing sentences; STAMMA says to be patient and simply listen.",
                "Make it visual: write key words, point, draw or show photos.",
                "Check what you understood: \"So you mean tomorrow?\"",
                "Talk to the person, not their companion, and never use their device without permission.",
            ]),
        ],
        "check": [
            "Can the vocabulary grow and change with you?",
            "Can it be used quickly enough for everyday conversation?",
            "Is the voice one you are comfortable with?",
            "Is there a low-tech backup for when a device needs charging or breaks?",
            "Can you communicate urgent needs, such as pain, quickly?",
            "Do the people around you know how to use your system?",
            "Is vocabulary backed up, and is there a printed board for emergencies?",
        ],
        "steps": [
            ("Note your common phrases", "Write down ten things you say most often, then save them in a phrase app or on a card."),
            ("Try a text-to-speech app", "Use it in a low-pressure setting first, such as ordering a coffee."),
            ("Tell people what helps", "Share a short note: give me time, ask yes/no questions, don't finish my sentences."),
        ],
        "helpers": [
            ("Speech and language therapist", "Can assess communication and recommend AAC and strategies."),
            ("AAC specialist service", "Can trial and set up high-tech systems, including eye gaze."),
            ("Voice banking support", "Specialist teams can help record your voice early if speech may change."),
            ("Specialized AAC service", "Assesses for complex communication aids, including eye gaze and switch access."),
            ("Occupational therapist", "Helps with positioning and mounting so you can reach your device reliably."),
            ("Peer groups and AAC users", "Experienced users share practical tips that professionals may not know."),
        ],
        "note": "If a progressive condition may affect your speech, ask about voice and message banking early, while recording is easier.",
        "facts": [
            ("ASHA, the American Speech-Language-Hearing Association, says the idea that AAC stops people talking or slows language development is false.", "ASHA: Augmentative and alternative communication", "https://www.asha.org/public/speech/disorders/aac/"),
            ("The NHS says stroke is the most common cause of aphasia, and that aphasia is treated with speech and language therapy.", "NHS: Aphasia", "https://www.nhs.uk/conditions/aphasia/"),
            ("The NHS estimates stammering affects around 1 in 50 adults, and around 1 in 12 young children go through a phase of stammering.", "NHS: Stammering", "https://www.nhs.uk/conditions/stammering/"),
            ("The Royal College of Speech and Language Therapists says voice and message banking are best done before speech changes significantly.", "RCSLT: Voice banking", "https://rcslt.org/speech-and-language-therapy/clinical-information/voice-banking"),
            ("In the UK, deaf, hard of hearing and speech-impaired people can text 999 after registering for emergencySMS by texting \"register\" to 999.", "Relay UK: Contact 999", "https://www.relayuk.bt.com/how-to-use-relay-uk/contact-999-using-relay-uk.html"),
        ],
        "faq": [
            ("Will AAC stop my child from learning to talk?", "No. ASHA says this is a myth, and that AAC can actually help with speech and language development."),
            ("Do I need to prove certain skills before getting AAC?", "No. People learn AAC by using it, and starting early is usually better."),
            ("What's the difference between aphasia and dysarthria?", "Aphasia affects language: finding, understanding, reading and writing words. Dysarthria affects the muscles used for speech, so language itself is usually unaffected."),
            ("How should I talk to someone who stammers?", "Be patient and listen, don't finish their sentences or give advice like \"slow down\", and keep natural eye contact."),
            ("What is voice banking?", "Recording your voice so a communication device can speak in a synthetic version of it. Message banking records specific phrases in your own voice."),
            ("Is \"nonverbal\" the right word?", "Many people prefer \"nonspeaking\" or \"minimally speaking\", because they use words through AAC or writing. Ask the person what they prefer."),
            ("How can I make phone calls without speaking?", "Use typing-to-speech features, AAC apps that speak into calls, relay services, or switch to text and email where possible."),
            ("Do services have to accept AAC?", "In the US, the ADA covers speech disabilities. In the UK, the Equality Act requires reasonable adjustments, and the NHS in England must meet communication needs."),
            ("Can I use AAC only some of the time?", "Yes. Many people speak at some times and use AAC at others, depending on energy, stress or the situation. Using AAC doesn't mean speech was ever faked."),
            ("What is a communication passport?", "A short document, often with photos, that explains how someone communicates and what helps. It's useful for hospitals, schools and new carers."),
            ("How do I contact emergency services if I can't speak?", "In the UK, register for emergencySMS by texting \"register\" to 999, or use Relay UK with 18000. In the US, check whether text-to-911 works where you live."),
        ],
    },
    {
        "slug": "shoulders-arms-and-hands",
        "anchor": "hands",
        "title": "Shoulders, arms, and hands",
        "short": "Shoulders, arms & hands",
        "description": "Voice control, switches, adaptive keyboards and everyday aids for reach, grip and tremor.",
        "intro": [
            "Limb differences, arthritis, repetitive strain, tremor, stroke and other conditions can affect reach, grip, precision, strength or comfort. Pain and stiffness may change through the day.",
            "A task should not depend on one particular movement. Changing the input method, or the object itself, can open a different route.",
        ],
        "involves": [
            ("Grip and strength", "Opening jars, turning keys or holding a phone may be painful or difficult."),
            ("Precision", "Small buttons, touchscreens and handwriting can be hard with tremor or reduced dexterity."),
            ("Reach", "High shelves, back fastenings or using both hands at once may not be practical."),
            ("Repetition", "Typing, scrolling or clicking for long periods can cause pain or fatigue."),
            ("Twisting and pinching", "Jars, keys, taps and buttons often need movements that arthritis or weakness make painful."),
            ("Typing and touchscreens", "Keyboards, mice and small touch targets can cause strain, or be hard with tremor or limited movement."),
            ("Dressing and grooming", "Fastenings, laces, hair and nails need reach and fine control."),
            ("Pain and endurance", "Even when a movement is possible, repeating it can build pain or fatigue through the day."),
        ],
        "tools": [
            ("Already on many devices", [
                "Voice control to navigate, type and run commands (Voice Control on Apple, Voice Access on Android and Windows).",
                "Touch accommodations: adjust hold duration, ignore repeated touches, or use a single tap.",
                "Sticky keys, slow keys and keyboard shortcuts.",
                "On-screen shortcuts such as AssistiveTouch or the Accessibility Menu.",
                "Switch Control (Apple) and Switch Access (Android) to control devices with any reliable movement.",
                "AssistiveTouch or the Android Accessibility Menu for on-screen buttons instead of gestures.",
            ]),
            ("Low-tech and everyday", [
                "Wide-grip cutlery, pens and kitchen tools.",
                "Jar openers, tap turners and key turners.",
                "Dressing aids such as button hooks, zip pulls and long-handled shoehorns.",
                "Non-slip mats to hold items steady.",
                "Built-up or padded handles for cutlery, pens and toothbrushes.",
                "Lever taps and door handles instead of round knobs.",
            ]),
            ("Specialist options", [
                "Switch access to control devices with one or two simple movements.",
                "Adaptive keyboards, keyguards, trackballs and head or mouth pointers.",
                "Arm supports and mounts for phones and tablets.",
                "Prosthetics as optional, individualized tools, not a requirement for independence or belonging.",
                "Eye-gaze cameras for people with little or no hand movement.",
                "Body-powered, myoelectric or activity-specific prostheses, if you want one.",
            ]),
            ("At the desk", [
                "OSHA recommends wrists in line with forearms, elbows close to the body and the top of the monitor at or just below eye level.",
                "Trackballs, vertical mice and compact or one-handed keyboards.",
                "Dictation and keyboard shortcuts to cut keystrokes.",
                "Breaks and changes of activity, which UK employers must make sure display screen workers can take.",
            ]),
        ],
        "check": [
            "Does it reduce pain and effort, or move the strain somewhere else?",
            "Can it be positioned where you can actually reach it?",
            "How does it work when you're tired, or on a bad pain day?",
            "Can you try it before buying?",
            "Can you try it before buying, or return it if it doesn't suit you?",
            "Will it work on both good and bad days?",
            "Does it make another movement harder, such as a heavy weighted utensil tiring your shoulder?",
        ],
        "steps": [
            ("Try voice for one task", "Use dictation for messages or voice control to open apps for a few days."),
            ("Swap one object", "Replace one painful everyday item, such as a pen or mug, with a wider-grip version."),
            ("Adjust touch settings", "Change hold duration or tap settings so accidental touches stop counting."),
        ],
        "helpers": [
            ("Occupational therapist", "Can assess everyday tasks and recommend aids, splints and adaptations."),
            ("Hand therapist or physiotherapist", "Can help with pain, strength and joint protection."),
            ("Prosthetist", "Can discuss whether a prosthesis would help, and fit and adjust it."),
            ("Hand therapist", "Specializes in hand, wrist and elbow conditions, including splints."),
            ("Prosthetist", "Designs, fits and maintains prostheses."),
            ("Assistive technology specialist", "Sets up voice control, switches, eye gaze and alternative keyboards."),
        ],
        "note": "Fit, positioning, fatigue and the environment matter as much as a feature list.",
        "facts": [
            ("The NHS says RSI can affect shoulders, elbows, forearms, wrists, hands and fingers, and often gets better on its own; resting for more than a few days can make the area weaker.", "NHS: Repetitive strain injury", "https://www.nhs.uk/conditions/repetitive-strain-injury-rsi/"),
            ("Mayo Clinic advises using larger joints, avoiding tight pinching and using aids such as padded handles and jar openers to protect arthritic hands.", "Mayo Clinic: Joint protection", "https://mayoclinic.org/diseases-conditions/arthritis/in-depth/joint-protection/art-20546794"),
            ("In Great Britain, the Health and Safety Executive says employers must assess display screen workstations, provide breaks or changes of activity, training, and an eye test if asked.", "HSE: Display screen equipment", "https://www.hse.gov.uk/msd/dse/index.htm"),
            ("The MSD Manual says body-powered prostheses are the most often prescribed, being relatively affordable, durable and lower maintenance.", "MSD Manual: Options for limb prostheses", "https://www.msdmanuals.com/professional/special-subjects/limb-prosthetics/options-for-limb-prostheses"),
            ("The National Tremor Foundation suggests resting elbows on the table, raising your plate and using two-handled or weighted cups to make eating and drinking easier.", "National Tremor Foundation: Helpful hints", "https://tremor.org.uk/helpful-hints"),
        ],
        "faq": [
            ("Can I use my phone without using my hands?", "Yes. Voice Control (Apple), Voice Access (Android) and voice access (Windows) let you control the whole device by speaking."),
            ("What's a switch?", "A button you can press with any reliable movement, such as your head, chin, knee or foot, to select items on a screen as they're highlighted."),
            ("How do I stop my RSI getting worse?", "Keep active within limits, change how you work, take breaks, set up your workstation well, and see a GP if it isn't improving. In many UK areas you can refer yourself to physiotherapy."),
            ("Do I need a prosthesis?", "No. A prosthesis is a choice. Many people with limb differences are fully independent without one, using adapted techniques and tools."),
            ("Where can I buy daily living aids?", "Many simple aids are sold in ordinary shops and online. An occupational therapist can recommend what fits, and some equipment may be provided after an assessment."),
            ("What helps with tremor when eating?", "Sit at a table, rest your elbows on it, raise the plate, and try weighted cutlery or two-handled cups."),
            ("Can my employer help?", "Yes. Employers must consider reasonable adjustments such as voice recognition software or alternative keyboards. Access to Work (UK) can help pay."),
            ("Is pain in my arm ever an emergency?", "Sudden weakness or numbness in one arm, especially with a drooping face or slurred speech, can be a stroke. Call your emergency number."),
            ("Is voice control accurate enough for work?", "For many people, yes, especially with a good headset microphone and some practice. Combining voice with a few keyboard shortcuts or a switch often works best."),
            ("What are universal cuffs?", "Straps that fit around the hand and hold a utensil, pen or tool, so you don't need to grip it."),
            ("How can I make my desk more comfortable?", "Keep wrists in line with forearms, elbows close and supported, and the top of the monitor at or just below eye level, as OSHA recommends. Take regular breaks."),
        ],
    },
    {
        "slug": "spine-and-mobility",
        "anchor": "mobility",
        "title": "Spine and whole-body mobility",
        "short": "Spine & mobility",
        "description": "Wheelchairs, seating, environmental controls and route planning for whole-body mobility.",
        "intro": [
            "Spinal cord injury, cerebral palsy, multiple sclerosis (MS), muscular dystrophy and other conditions can affect movement, balance, posture and positioning in varied ways. Needs may be stable or change over time.",
            "Mobility support is about comfort, choice and access, not a hierarchy of how people move. Using a wheelchair can mean more freedom, not less.",
        ],
        "involves": [
            ("Getting around", "Distance, steps, slopes and surfaces affect which routes and places are practical."),
            ("Positioning and comfort", "Seating and posture affect pain, skin health, breathing and energy."),
            ("Reaching controls", "Light switches, doors and appliances may be out of reach or hard to operate."),
            ("Transfers", "Moving between bed, chair, car and toilet may need equipment or assistance."),
            ("Transfers", "Moving between a bed, chair, toilet or car can be the hardest and riskiest part of the day."),
            ("Pressure and skin", "Sitting or lying for long periods can cause pressure ulcers if position isn't changed."),
            ("Steps and surfaces", "Steps, kerbs, slopes, gravel and broken pavements can block routes entirely."),
            ("Equipment breakdowns", "A broken chair or flat battery can leave you stuck, so repairs matter."),
        ],
        "tools": [
            ("Already on many devices", [
                "Voice assistants and smart-home apps to control lights, heating and plugs.",
                "Switch control and voice control for phones and computers.",
                "Maps with wheelchair-accessible route options, where available.",
                "Phone mounts that attach to wheelchairs or beds.",
                "Map apps with step-free or wheelchair-accessible routes where available.",
                "Voice assistants to control lights, heating and doors without moving.",
            ]),
            ("Low-tech and everyday", [
                "Grab rails, reachers and lever-style handles.",
                "Portable ramps and threshold ramps.",
                "Transfer boards and turning aids.",
                "Rearranging rooms to keep everyday items within reach.",
                "Transfer boards, bed levers and raised toilet seats.",
                "Pressure-relief cushions, chosen with an assessment.",
            ]),
            ("Specialist options", [
                "Manual and powered wheelchairs, with individually assessed seating.",
                "Pressure-relief cushions and mattresses.",
                "Environmental control systems for doors, windows, beds and TVs.",
                "Hoists, standing frames and wheelchair-accessible vehicles.",
                "Power-assist add-ons for manual wheelchairs.",
                "Tilt-in-space, recline and seat raise on powered chairs.",
            ]),
            ("Funding and parking", [
                "England: eligible wheelchair users have a legal right to a personal wheelchair budget, since December 2019.",
                "US: Medicare Part B covers medically necessary wheelchairs and scooters with a face-to-face exam and prescription.",
                "England: Blue Badge parking for people who meet the criteria, including some with non-visible conditions.",
                "EU: the EU parking card should be recognized in all EU countries.",
            ]),
        ],
        "check": [
            "Has your seating been assessed by someone qualified?",
            "Will it fit through your doors, into your car and onto transport you use?",
            "Who repairs it, and how quickly, if it breaks?",
            "What's the backup if a powered device or smart control fails?",
            "Will it fit through your doors, into your car and onto local transport?",
            "Who repairs it, and how quickly?",
            "Has someone checked the fit, height or seating for your body?",
        ],
        "steps": [
            ("Map one barrier", "Note one place at home where reaching or moving is hardest."),
            ("Try a smart control", "Put one lamp or appliance on a smart plug you can control by voice or app."),
            ("Plan one trip", "Check access information for one regular journey, and contact the venue to confirm details."),
        ],
        "helpers": [
            ("Wheelchair and seating service", "Can assess, prescribe and adjust wheelchairs and seating."),
            ("Occupational therapist", "Can advise on home adaptations, transfers and equipment."),
            ("Physiotherapist", "Can help with posture, movement, strength and pain management."),
            ("Wheelchair service and seating specialists", "Assess, prescribe and maintain wheelchairs and specialist seating."),
            ("Tissue viability nurse", "Advises on pressure care, cushions and mattresses."),
            ("Spinal cord injury team", "Provides specialist care, including bladder, bowel and skin care."),
        ],
        "note": "Map access information can be outdated. Check important details with the venue or transport provider and plan alternatives where possible.",
        "facts": [
            ("The NHS advises calling 999 or going to A&E if back pain comes with numbness around the genitals or bottom, bladder or bowel changes, or weakness or numbness in both legs.", "NHS: Back pain", "https://www.nhs.uk/conditions/back-pain/"),
            ("The NHS advises changing position regularly and checking skin every day to help prevent pressure ulcers.", "NHS: Pressure ulcers", "https://www.nhs.uk/conditions/pressure-sores/"),
            ("NHS physiotherapy guidance says a walking stick handle should be at wrist height, held in the hand opposite the weaker leg.", "South Tees NHS: How to use walking sticks", "https://www.southtees.nhs.uk/resources/how-to-use-walking-sticks/"),
            ("US ADA Standards set a maximum ramp slope of 1:12, a 30-inch maximum rise per run and handrails on both sides when the rise is more than 6 inches.", "US Access Board: Ramps and curb ramps", "https://www.access-board.gov/ada/guides/chapter-4-ramps-and-curb-ramps/"),
            ("Medicare Part B usually leaves you paying 20% of the approved amount for a wheelchair or scooter after the deductible, if the supplier accepts assignment.", "Medicare.gov: Wheelchairs and scooters", "https://www.medicare.gov/coverage/wheelchairs-scooters"),
        ],
        "faq": [
            ("Is it okay to use a wheelchair if I can walk?", "Yes. Many people use a wheelchair part-time, for long distances or on tired days, so they can save energy for what matters."),
            ("How do I get a wheelchair?", "In England, ask your GP or therapist about a referral to the NHS wheelchair service. In the US, Medicare, Medicaid or insurance may cover one with a prescription."),
            ("What height should my walking stick be?", "The handle should be at wrist height when you stand straight with your arms by your sides. Ask a physiotherapist to check."),
            ("Which hand should I hold my stick in?", "The hand opposite your weaker or painful leg."),
            ("How can I prevent pressure sores?", "Change position regularly, use a properly assessed cushion, check your skin daily, and get help early for red, hot or broken skin."),
            ("What is a Changing Places toilet?", "An accessible toilet with a hoist and adult-sized changing bench, for people who need more space and equipment than a standard accessible toilet."),
            ("What should I do if my wheelchair breaks?", "Contact your approved repairer or supplier straight away, ask about a loan chair, and keep the repair number with you."),
            ("When is back pain an emergency?", "With numbness around the genitals or bottom, new bladder or bowel problems, or weakness or numbness in both legs. Call your emergency number."),
            ("Can I use a mobility scooter on the road?", "Rules differ by country and by type of scooter. Check your national rules before using a scooter on roads or pavements."),
            ("What should I check before a long journey in my wheelchair?", "Charge batteries, check tyres and brakes, pack tools and a puncture kit, and carry details of your chair's weight, size and battery type if flying."),
            ("Who can help me choose the right cushion?", "A wheelchair service, occupational therapist or tissue viability nurse can assess your pressure care needs and recommend a cushion."),
            ("Can a ramp be too steep?", "Yes. US ADA Standards set a maximum slope of 1:12 for ramps in public buildings, and gentler slopes are easier for most people."),
        ],
    },
    {
        "slug": "energy-and-pain",
        "anchor": "energy",
        "title": "Energy, pain, and internal conditions",
        "short": "Energy & pain",
        "description": "Pacing, remote access and comfort tools for chronic pain, fatigue, long COVID and internal conditions.",
        "intro": [
            "Chronic pain, ME/CFS, long COVID, fibromyalgia, and heart, lung, gut or autoimmune conditions may affect what is manageable from one day to the next. Symptoms can fluctuate, and pushing too hard can lead to a crash later.",
            "Needs can be substantial even when they are not visible. Rest, pacing and remote participation are valid choices, not signs of giving up.",
        ],
        "involves": [
            ("Limited energy", "Everyday tasks may use up energy that doesn't return quickly after rest."),
            ("Pain", "Ongoing pain can affect sleep, concentration, mood and movement."),
            ("Unpredictability", "Good and bad days can be hard to plan around, for you and for others."),
            ("Being believed", "Invisible symptoms are sometimes doubted, which adds its own strain."),
            ("Post-exertional malaise", "With ME/CFS, symptoms can get worse after even small amounts of physical, mental or social activity, often a day or two later."),
            ("Boom and bust", "Doing a lot on good days and crashing afterwards is a common, exhausting cycle."),
            ("Brain fog", "Problems with memory and concentration often come with long COVID, ME/CFS and fibromyalgia."),
            ("Being believed", "Invisible symptoms can mean having to explain and justify your needs again and again."),
        ],
        "tools": [
            ("Already on many devices", [
                "Calendar blocks for rest, scheduled as seriously as appointments.",
                "Online shopping, banking and appointments to save trips.",
                "Smart-home controls for lights and heating from bed or sofa.",
                "Notes or symptom diaries, if tracking helps rather than adds worry.",
                "Timers and gentle reminders to stop and rest before you need to.",
                "Do not disturb and focus modes to protect rest time.",
            ]),
            ("Low-tech and everyday", [
                "A perching stool for kitchen tasks and washing.",
                "Heat packs, supportive pillows and comfortable seating.",
                "Splitting tasks into smaller pieces across the day or week.",
                "A \"bad day\" plan: easy meals, a short to-do list and who to call.",
                "Perching stools, shower chairs and trolleys to save energy at home.",
                "A written flare plan made on a good day.",
            ]),
            ("Specialist options", [
                "Pacing apps that estimate activity load (heart-rate based pacing is used by some people with ME/CFS and long COVID).",
                "Mobility aids such as a wheelchair or scooter for longer distances, to save energy.",
                "TENS machines, used as advised by a clinician.",
                "Optional wearables that record trends you may choose to discuss with a clinician.",
                "Pain management programmes combining movement, psychological therapy and education.",
                "Wheelchairs, Blue Badges or stairlifts, which NICE recommends considering for people with moderate to very severe ME/CFS.",
            ]),
            ("At work and study", [
                "Flexible hours, remote working and a phased return after sick leave.",
                "Rest breaks and somewhere to lie down.",
                "Extended deadlines, recorded lectures and exams at home.",
                "Agreeing in advance what happens on bad days.",
            ]),
        ],
        "check": [
            "Does it save energy, or cost energy to use and maintain?",
            "Can you turn off goals, streaks and prompts to do more?",
            "Will it work on your worst days, not just your better ones?",
            "Who sees the health data it collects?",
            "Does it respect your energy limits, or push you towards fixed targets?",
            "Does it help on your worst days, not only your best?",
            "Is it suited to your specific condition, such as ME/CFS?",
        ],
        "steps": [
            ("Notice your energy", "For a week, note which tasks drain you most and when you have most energy."),
            ("Protect one rest", "Schedule one rest period each day and treat it as fixed."),
            ("Remove one trip", "Move one regular errand online or have it delivered."),
        ],
        "helpers": [
            ("Doctor or specialist clinic", "Can investigate symptoms, manage medication and refer to services."),
            ("Pain management or fatigue service", "Can teach pacing and coping strategies tailored to your condition."),
            ("Occupational therapist", "Can help you plan activity and adapt tasks to save energy."),
            ("Pain management service", "Offers pain management programmes, therapies and medication review."),
            ("ME/CFS and post-COVID services", "Help with energy management, symptoms and care plans."),
            ("Physiotherapist", "Helps with movement suited to your condition, within your energy limits."),
        ],
        "note": "Wearables do not diagnose conditions. Tracking is optional, and no app should pressure you to exercise, push through symptoms, or meet someone else's targets.",
        "facts": [
            ("NICE calls pain lasting more than 3 months chronic pain, and suggests it may affect a third to a half of the UK population.", "NICE: Chronic primary pain", "https://www.nice.org.uk/news/articles/nice-recommends-range-of-treatments-for-people-with-chronic-primary-pain"),
            ("NICE recommends exercise programmes, CBT, acceptance and commitment therapy and acupuncture for chronic primary pain, and advises against starting paracetamol, NSAIDs, benzodiazepines or opioids for it.", "NICE: Chronic primary pain", "https://www.nice.org.uk/news/articles/nice-recommends-range-of-treatments-for-people-with-chronic-primary-pain"),
            ("NICE advises against offering people with ME/CFS any programme with fixed incremental increases in physical activity, such as graded exercise therapy.", "NICE NG206: ME/CFS recommendations", "https://www.nice.org.uk/guidance/ng206/chapter/recommendations"),
            ("The CDC estimates as many as 3.3 million people in the US have ME/CFS, most of them undiagnosed.", "CDC: ME/CFS clinical overview", "https://www.cdc.gov/me-cfs/hcp/clinical-overview/index.html"),
            ("The NHS describes long COVID as COVID-19 symptoms lasting longer than 12 weeks, such as fatigue, breathlessness, joint pain and brain fog.", "NHS: Long COVID", "https://www.nhs.uk/conditions/covid-19/long-term-effects-of-covid-19-long-covid/"),
        ],
        "faq": [
            ("What is pacing?", "Planning activity so that you stay within the energy you have, with rest built in, instead of overdoing it and crashing."),
            ("Should I push through fatigue?", "Usually not. Headway says you can't push your way through fatigue after brain injury, and NICE advises energy management for ME/CFS rather than fixed increases."),
            ("Is graded exercise therapy recommended for ME/CFS?", "NICE says not to offer it, or any programme with fixed incremental increases in activity, to people with ME/CFS."),
            ("Does CBT mean my pain is in my head?", "No. CBT and ACT help you manage the impact of pain and reduce distress. NICE says CBT for ME/CFS supports symptom management but is not a cure."),
            ("Which painkillers help chronic pain?", "That's a question for your doctor or pharmacist. NICE advises against starting some common painkillers for chronic primary pain, so ask for a review rather than changing medicines yourself."),
            ("Is it okay to use a wheelchair for fatigue?", "Yes. NICE recommends considering aids such as wheelchairs for people with moderate to very severe ME/CFS, and they can save energy with many conditions."),
            ("How do I explain my condition to others?", "Explain that your energy varies and a good day doesn't mean you're better. Community ideas like spoon theory can help."),
            ("When should I see a doctor?", "For new, different or worsening symptoms, if low mood lasts more than a couple of weeks, or if pain or fatigue is stopping you eating, drinking or looking after yourself."),
            ("What is post-exertional malaise?", "A worsening of symptoms after even minimal physical, mental, emotional or social activity, typically starting 12 to 48 hours later. It's a key feature of ME/CFS."),
            ("Can I get help at work for a fluctuating condition?", "Yes. Employers must consider reasonable adjustments, such as flexible hours, remote working and rest breaks. Agree in advance what happens on bad days."),
            ("Is long COVID the same as ME/CFS?", "Not necessarily, but they can share symptoms such as fatigue, brain fog and symptoms worsening after activity. Ask your doctor about assessment and post-COVID services."),
            ("What should I put in a flare plan?", "Your early warning signs, what you'll cut back first, supplies to have ready, who to tell, and when to get medical help."),
        ],
    },
    {
        "slug": "hips-legs-and-feet",
        "anchor": "legs",
        "title": "Hips, knees, legs, and feet",
        "short": "Hips, legs & feet",
        "description": "Mobility aids, orthoses, prostheses and travel planning for balance, walking and endurance.",
        "intro": [
            "Limb loss, arthritis, joint replacement, foot drop, neuropathy and other conditions can change balance, walking or endurance. People may use different supports on different days, or in different places.",
            "Using an aid is a way to access life, not a failure to manage alone. The right aid can mean going further, with less pain and fewer falls.",
        ],
        "involves": [
            ("Balance", "Uneven ground, stairs, crowds and turning quickly may increase the risk of falling."),
            ("Distance and endurance", "Walking far, or standing in queues, may cause pain or exhaustion."),
            ("Stairs and steps", "Getting into buildings, vehicles or upstairs may need alternatives."),
            ("Footwear and fit", "Shoes, orthoses and prosthetic sockets need to fit well to stay comfortable."),
            ("Getting up and down", "Rising from chairs, beds, toilets and the floor can be hard with hip or knee pain or weak legs."),
            ("Stairs and kerbs", "Steps can become slow, painful or risky."),
            ("Feeling in the feet", "Nerve damage, for example from diabetes, can hide injuries and affect balance."),
            ("Fear of falling", "Worry about falling can make people move less, which weakens muscles and balance further."),
        ],
        "tools": [
            ("Already on many devices", [
                "Fall detection on some phones and watches, with emergency contacts set up.",
                "Maps and transport apps with step-free route options, where available.",
                "Ride-booking and transport apps that let you request accessible vehicles or assistance.",
                "Voice assistants to call someone without reaching the phone.",
                "Location sharing and emergency calling from phones and watches.",
                "Reminders for daily foot checks or exercises.",
            ]),
            ("Low-tech and everyday", [
                "Walking sticks, crutches, frames and rollators with seats.",
                "Stair rails on both sides, and good lighting on stairs.",
                "Removing trip hazards like loose rugs and trailing cables.",
                "Supportive footwear and long-handled sponges or sock aids.",
                "Non-slip bath mats, grab rails and a second stair rail.",
                "Sock aids, long-handled shoe horns and elastic laces.",
            ]),
            ("Specialist options", [
                "Ankle-foot orthoses (AFOs) and custom insoles.",
                "Prostheses, including activity-specific or microprocessor knees.",
                "Wheelchairs or scooters for longer distances.",
                "Stairlifts, through-floor lifts and level-access showers.",
                "A brace, splint or shoe insert for foot drop, or an electrical stimulation device for some people.",
                "Hand controls and other car adaptations for driving.",
            ]),
            ("Feet and footwear", [
                "Well-fitting shoes or slippers with good grip, as the NHS recommends to help prevent falls.",
                "Daily foot checks if you have diabetes, as the CDC advises.",
                "Custom insoles or orthoses from a podiatrist or orthotist.",
                "Wide-fit or extra-depth shoes to fit swelling or orthoses.",
            ]),
        ],
        "check": [
            "Has the aid been set to the right height or fitted by someone qualified?",
            "Will it work on the surfaces, slopes and stairs you actually face?",
            "Can it fold or fit into your car or onto public transport?",
            "Who contacts help after a fall alert, and do they know what to do?",
            "Has a professional checked the fit and height?",
            "Does it work on stairs, slopes and uneven ground you actually use?",
            "If it's a fall alert, who will respond, and how quickly?",
        ],
        "steps": [
            ("Check one route", "Walk through your home and note anything that could cause a trip or fall."),
            ("Set up an alert", "If your phone or watch has fall detection, turn it on and add an emergency contact."),
            ("Try an aid for distance", "Borrow or hire a rollator or wheelchair for a longer outing to see if it saves energy."),
        ],
        "helpers": [
            ("Physiotherapist", "Can assess walking and balance, and recommend and adjust aids."),
            ("Orthotist or prosthetist", "Can make and fit orthoses and prostheses."),
            ("Occupational therapist", "Can advise on home adaptations like rails, stairlifts and bathroom changes."),
            ("Podiatrist", "Looks after feet and advises on footwear and insoles."),
            ("Orthotist", "Makes and fits braces, splints and insoles."),
            ("Falls prevention service", "Assesses falls risk and runs strength and balance programmes."),
        ],
        "note": "Fall alerts can miss a fall or trigger by mistake. Battery, signal, setup and available responders affect whether help can be reached.",
        "facts": [
            ("The CDC says more than one in four older people fall each year, and that falls can be prevented.", "CDC: Older adult falls", "https://www.cdc.gov/falls/data-research/facts-stats/index.html"),
            ("The NHS recommends strength and balance exercises at least twice a week, plus daily activity, to help prevent falls.", "NHS: Falls", "https://www.nhs.uk/conditions/falls/"),
            ("The CDC advises people with diabetes to check their feet every day and never go barefoot, even indoors.", "CDC: Your feet and diabetes", "https://www.cdc.gov/diabetes/diabetes-complications/diabetes-and-your-feet.html"),
            ("The NHS says to wait at least 6 weeks before driving after a hip replacement, and to check with your doctor first.", "NHS: Recovering from a hip replacement", "https://www.nhs.uk/tests-and-treatments/hip-replacement/recovering-from-a-hip-replacement/"),
            ("The NHS says phantom limb pain after amputation is real, not imaginary, and often improves over time.", "NHS: Amputation", "https://www.nhs.uk/tests-and-treatments/amputation/"),
        ],
        "faq": [
            ("How can I reduce my risk of falling?", "Stay active, do strength and balance exercises, remove trip hazards, wear well-fitting shoes, have eye and hearing tests, and ask about medicines that affect balance."),
            ("What should I do if I fall and can't get up?", "Call for help with your phone or alarm, keep warm, keep moving your arms and legs, and change position about every 30 minutes until help arrives."),
            ("Should I help someone up after a fall?", "Not if they may have hurt their head, back, neck or hip, or can't get up. Call your emergency number and keep them warm."),
            ("What is foot drop?", "Difficulty lifting the front of the foot, which can cause tripping. A brace, physiotherapy or an electrical stimulation device may help."),
            ("Why are foot checks important with diabetes?", "Diabetes can reduce feeling in the feet, so injuries can go unnoticed. The CDC advises checking every day and getting help quickly for any sore."),
            ("What equipment will I need after a hip replacement?", "Usually crutches or a frame at first, a raised toilet seat and higher chairs. Your occupational therapist may suggest reachers and sock aids."),
            ("Can everyone have a prosthetic leg?", "Not everyone is suitable, the NHS says, because it needs extensive rehabilitation. A prosthetist will advise. Many people also use a wheelchair."),
            ("Can I still drive?", "Often yes, with adaptations such as an automatic gearbox, hand controls or a left-foot accelerator. A driving assessment center can advise."),
            ("Should I use a walking aid indoors?", "If your balance is unsteady, often yes. A physiotherapist can recommend the right aid and check that it fits your home."),
            ("How often should someone with diabetes have their feet checked?", "The CDC advises a check at every primary care visit and a full foot exam at least once a year, more often if you have nerve damage."),
            ("Can I do exercise with knee or hip arthritis?", "Usually yes. Gentle, regular activity such as swimming, cycling and strength exercises often helps. Ask a physiotherapist what suits you."),
            ("What should I do if my prosthesis rubs?", "Check your skin, stop using it if there's a wound, and contact your prosthetist. Limbs often change shape, so refitting is normal."),
        ],
    },
    {
        "slug": "work-and-employment",
        "anchor": "work",
        "title": "Work and employment",
        "short": "Work & employment",
        "description": "Remote and hybrid work, workplace adjustments, accessible interviews, assistive technology, self-employment and disclosure rights for disabled people.",
        "intro": [
            "Disabled people work in every kind of role, as employees, freelancers and business owners. The barriers are usually in how work is set up: fixed hours, inaccessible software or buildings, rigid recruitment, or a lack of understanding about what the law requires.",
            "In many countries, employers must make reasonable adjustments (also called reasonable accommodations) so disabled applicants and staff aren't put at a disadvantage. Many of these changes cost little or nothing.",
        ],
        "involves": [
            ("Getting hired", "Application forms, timed tests and interviews that don't fit how you communicate or process information."),
            ("Doing the job", "Hours, workload, workspace and software that work against you rather than with you."),
            ("Where you work", "Commuting, office noise or access that drain energy before work has started."),
            ("Your information", "Deciding whether, when and how to tell an employer about a disability."),
        ],
        "tools": [
            ("Already on many devices", [
                "Built-in screen readers, magnification, dictation and voice control on Windows and Mac.",
                "Live captions and transcripts in Teams, Zoom and Google Meet.",
                "Reading tools such as Immersive Reader, plus focus modes that pause notifications.",
                "Calendar reminders and task lists to plan work around energy and appointments.",
            ]),
            ("Adjustments to ask for", [
                "Flexible hours, home or hybrid working, or a phased return after absence.",
                "Extra time or a different format for tests and interviews.",
                "A quieter workspace, different lighting, or an adapted desk and chair.",
                "Written instructions, agendas in advance, and notes after meetings.",
            ]),
            ("Specialist options", [
                "Specialist screen readers, braille displays, and switch or eye-gaze access.",
                "Sign-language interpreters, human captioners (CART) and job coaches.",
                "Workstation and occupational health assessments.",
                "Government support schemes such as Access to Work in Great Britain.",
            ]),
        ],
        "check": [
            "Does the tool work with your employer's systems and security rules?",
            "Who pays for it, and who supports it if it breaks?",
            "Is the adjustment written down, with a date to review it?",
            "Will it still work if you change manager, team or role?",
        ],
        "steps": [
            ("Name one barrier", "Write down the one part of work or job-hunting that is hardest right now, and why."),
            ("Find one change", "Look up ideas for that barrier, for example in the Job Accommodation Network's free database."),
            ("Ask in writing", "Send a short, plain-language request to your manager, HR or the recruiter, and keep a copy."),
        ],
        "helpers": [
            ("Job Accommodation Network (JAN)", "Free, confidential US advice on accommodations, the ADA and self-employment, useful wherever you live."),
            ("Acas and Access to Work", "Free advice on workplace rights in Great Britain, and a government grant for support at work and interviews."),
            ("Trade unions and disability organizations", "Can advise, represent members and connect you with people who've faced similar barriers."),
        ],
        "note": "Employment law varies by country, employer size and situation, and time limits for claims can be short. This page is general information, not legal advice.",
    },
    {
        "slug": "education-and-learning",
        "anchor": "education",
        "title": "Education and learning",
        "short": "Education & learning",
        "description": "Accessible online learning, screen readers, captions and digital textbooks, exam arrangements, flexible study, note-taking tools and classroom accommodations.",
        "intro": [
            "Disabled students learn in every subject and at every level. The barriers are usually in how teaching is designed: lectures given only out loud, textbooks only in print, timed exams in a crowded hall, or a learning platform that doesn't work with assistive technology.",
            "Many countries require schools, colleges and universities to make reasonable adjustments or accommodations. Rights and processes differ by age and country, and at college level students usually have to ask.",
        ],
        "involves": [
            ("Getting the content", "Reading print, following spoken lectures, or using an online platform that doesn't work with your tools."),
            ("Showing what you know", "Timed, handwritten exams that test speed or handwriting rather than understanding."),
            ("Keeping up", "Fixed timetables and deadlines that don't fit fluctuating health or energy."),
            ("Asking for support", "Knowing who to ask, what evidence is needed, and how support changes between school and college."),
        ],
        "tools": [
            ("Already on many devices", [
                "Built-in screen readers, magnification, text-to-speech and dictation.",
                "Live captions in Teams, Zoom and Google Meet, and on phones and computers.",
                "Reading tools such as Immersive Reader, plus focus modes and reminders.",
                "Digital notebooks that combine typing, handwriting, audio and images.",
            ]),
            ("Accommodations to ask for", [
                "Extra time, rest breaks, a reader or scribe, or a separate room for exams.",
                "Slides, reading lists and recordings before or after class.",
                "Accessible formats such as EPUB, large print or braille.",
                "Flexible deadlines, a reduced course load, or online attendance.",
            ]),
            ("Specialist options", [
                "Accessible textbook libraries such as Bookshare (US) and RNIB Bookshare (UK).",
                "Human captioners, sign-language interpreters and specialist note takers.",
                "Specialist screen readers, braille displays and assistive technology training.",
                "Funding such as Disabled Students' Allowance for UK higher education.",
            ]),
        ],
        "check": [
            "Does the learning platform work with your assistive technology, including for quizzes and exams?",
            "Are captions on recorded lectures accurate, or only automatic?",
            "Are your agreed adjustments written down and shared with every tutor?",
            "What's the deadline for requesting exam arrangements this term?",
        ],
        "steps": [
            ("Name one barrier", "Pick the part of learning that's hardest right now: reading, lectures, exams or deadlines."),
            ("Find the right person", "Contact the SENCo at school, or the disability service at college or university."),
            ("Ask in writing", "Describe the barrier and suggest what would help, and keep a copy."),
        ],
        "helpers": [
            ("Disability services and SENCos", "Arrange adjustments, exam arrangements, note takers and accessible formats."),
            ("Assistive technology trainers", "Help you get the most from screen readers, dictation and study tools."),
            ("Advice and advocacy services", "Give free help with education plans, appeals and complaints."),
        ],
        "note": "Education law differs by country, age and type of institution, and is changing in some places. This page is general information, not legal advice.",
    },
    {
        "slug": "travel-and-transportation",
        "anchor": "travel",
        "title": "Travel and transportation",
        "short": "Travel & transport",
        "description": "Accessible buses, trains and airports, wheelchair-friendly planning, assistance services, travel apps, communication cards and accessible places to stay.",
        "intro": [
            "Disabled people travel for work, family and adventure. The barriers are usually in the journey's design: steps onto trains, broken lifts, announcements only spoken aloud, damaged wheelchairs, and hotel rooms described as accessible that aren't.",
            "Many countries give disabled passengers a legal right to free assistance at airports and stations. Booking ahead helps, and knowing your rights makes it easier to travel independently and confidently.",
        ],
        "involves": [
            ("Getting on board", "Steps, gaps and broken lifts between the street, the platform and the vehicle."),
            ("Finding your way", "Signs, announcements and gate changes that aren't accessible to everyone."),
            ("Keeping your equipment safe", "Wheelchairs and mobility aids damaged or delayed in transit."),
            ("Somewhere to stay", "Rooms and destinations whose accessibility is vague or overstated."),
        ],
        "tools": [
            ("Already on many devices", [
                "Maps with wheelchair-accessible transit routes and step-free station information.",
                "Live captions and notifications for gate and platform changes.",
                "Phone notes or apps that work as communication cards.",
                "Camera apps that read signs, menus and screens aloud.",
            ]),
            ("Services to ask for", [
                "Free assistance at airports and stations, booked in advance or on the day.",
                "Ramps, priority seating and wheelchair spaces on buses and trains.",
                "Help through airport security, such as TSA Cares in the US.",
                "Accessible hotel rooms described in detail before you book.",
            ]),
            ("Specialist options", [
                "Paratransit and wheelchair-accessible taxis.",
                "Recognised schemes such as the Hidden Disabilities Sunflower and JAM Card.",
                "Specialist accessible travel agents and tours.",
                "Mobility equipment hire and repair at your destination.",
            ]),
        ],
        "check": [
            "Is there step-free access at both ends of the journey, including lifts?",
            "Have you booked assistance and got written confirmation?",
            "Does the carrier know your wheelchair's size, weight and battery type?",
            "Does the accommodation describe its accessible features in enough detail?",
        ],
        "steps": [
            ("Map the journey", "List each stage, from front door to hotel room, and where a barrier could appear."),
            ("Book assistance", "Contact the airline, rail company or operator, and keep the confirmation."),
            ("Pack a plan B", "Carry your equipment details, a communication card and who to call if something goes wrong."),
        ],
        "helpers": [
            ("Operators' accessibility teams", "Arrange assistance, seating and carriage of mobility equipment."),
            ("Airport and station assistance staff", "Help you through the terminal and on and off the vehicle."),
            ("Specialist travel agents and groups", "Share accessible destinations, hotels and first-hand reviews."),
        ],
        "note": "Passenger rights differ by country, operator and type of transport, and some rules are changing. This page is general information, not legal advice.",
    },
    {
        "slug": "independent-living-and-smart-homes",
        "anchor": "home",
        "title": "Independent living and smart homes",
        "short": "Independent living & smart homes",
        "description": "Voice-controlled appliances, smart lighting, locks and security, accessible kitchens and bathrooms, reminders and routines, home modifications and affordable equipment.",
        "intro": [
            "Home should be the easiest place to be yourself. Light switches out of reach, doors that are hard to answer, a bath with a high side, or medicines that are easy to forget can make everyday tasks take more effort than they need to.",
            "Smart technology, simple equipment and changes to the home can help. Many of the most useful options are cheap or free, and grants and assessments can help with bigger changes.",
        ],
        "involves": [
            ("Controlling your space", "Reaching switches, answering the door, adjusting heating and lighting."),
            ("Everyday tasks", "Cooking, washing and using the toilet safely and with less effort."),
            ("Remembering and planning", "Medicines, appointments, bills and household chores."),
            ("Getting around the home", "Steps, stairs, narrow doorways and furniture at the wrong height."),
        ],
        "tools": [
            ("Already on many devices", [
                "Voice assistants that control lights, plugs, heating and locks.",
                "Reminders, routines and shared lists on phones and smart speakers.",
                "Phone accessibility features that operate smart home apps by switch, eyes or voice.",
                "Video doorbells and alerts sent to your phone.",
            ]),
            ("Simple equipment", [
                "Smart plugs, motion-sensor lights and lever taps.",
                "Grab rails, shower seats, raised toilet seats and non-slip mats.",
                "Perching stools, kettle tippers, reachers and jar openers.",
                "Automatic pill dispensers and personal alarms.",
            ]),
            ("Bigger changes", [
                "Ramps, stairlifts, widened doors and level-access showers.",
                "Smart locks and automatic door openers.",
                "Riser-recliner chairs, profiling beds and adjustable tables.",
                "Grants such as the Disabled Facilities Grant (UK) and VA HISA (US).",
            ]),
        ],
        "check": [
            "Is there a non-smart way to open the door and call for help if the internet or power fails?",
            "Does the device work with the assistant and accessibility features you already use?",
            "How long will the maker provide security updates?",
            "Have you asked for an assessment before paying for equipment or adaptations?",
        ],
        "steps": [
            ("Name one task", "Pick the job at home that takes the most effort or feels least safe."),
            ("Try the simplest fix", "A smart plug, a grab rail or a reminder may be enough."),
            ("Ask about assessments and grants", "An occupational therapist or council can advise and may fund bigger changes."),
        ],
        "helpers": [
            ("Occupational therapists", "Assess daily tasks and recommend equipment and adaptations."),
            ("Councils and assistive technology programs", "Provide assessments, loans, equipment and grants."),
            ("Trusted installers", "Fit rails, lifts, smart switches and door openers safely."),
        ],
        "note": "Grants, rules and device features vary by country and change over time. This page is general information, not professional advice.",
    },
    {
        "slug": "relationships-and-social-life",
        "anchor": "social",
        "title": "Relationships and social life",
        "short": "Relationships & social life",
        "description": "Building friendships, dating and relationships, accessible social events, communication differences, boundaries, and reducing isolation.",
        "intro": [
            "Disabled people make friends, date, fall in love, marry and enjoy a social life like anyone else. What gets in the way is usually the setting: inaccessible venues, noisy rooms, other people's assumptions, cost and energy, or benefit rules that penalise having a partner.",
            "Connection can look many ways, from one close friend to a busy social life, in person or online. The aim is the kind and amount of contact that feels right to you.",
        ],
        "involves": [
            ("Meeting people", "Finding groups, places and activities that work for your body, energy and communication."),
            ("Relationships", "Dating, intimacy, partnership and marriage, including how they affect care and benefits."),
            ("Being understood", "Communication differences that both sides need to bridge."),
            ("Feeling included", "Events, venues and attitudes that leave people out."),
        ],
        "tools": [
            ("Already on many devices", [
                "Video calls with live captions, and text-based chat.",
                "AAC apps and phone notes that work as communication cards.",
                "Shared calendars and reminders to keep in touch.",
                "Online groups, forums and games to connect from home.",
            ]),
            ("Support to ask for", [
                "Accessible venues, quiet spaces and information in advance of events.",
                "Interpreters, captions or extra time in conversations.",
                "Benefits advice before marrying or moving in together.",
                "Sexual health and occupational therapy advice on intimacy.",
            ]),
            ("Community options", [
                "Disabled people's organisations and peer support groups.",
                "Befriending schemes and social prescribing.",
                "Adaptive sports, hobby groups and volunteering.",
                "Domestic abuse services that offer accessible support.",
            ]),
        ],
        "check": [
            "Does the venue or activity work for your access, energy and communication needs?",
            "Have you told people what helps, if you want to?",
            "Could marriage or moving in together change your benefits?",
            "Is someone controlling your money, medication, equipment or who you see?",
        ],
        "steps": [
            ("Pick one connection", "Choose one person or group you'd like to see more of."),
            ("Make it work for you", "Suggest a place, time and format that fits your energy and access needs."),
            ("Ask for what helps", "Share a simple line about what makes it easier, and keep the boundaries you need."),
        ],
        "helpers": [
            ("Disabled people's organisations", "Run peer groups, social events and advocacy."),
            ("Befriending and social prescribing", "Connect you with volunteers and community activities."),
            ("Benefits advisers and relationship services", "Help you plan, and support individuals and couples."),
        ],
        "note": "Benefit rules and laws differ by country and change over time. This page is general information, not legal or relationship advice. If you're in danger, contact emergency services.",
    },
    {
        "slug": "money-and-financial-services",
        "anchor": "money",
        "title": "Money and financial services",
        "short": "Money & finance",
        "description": "Accessible banking apps, screen-reader-friendly services, digital payments and security, budgeting, insurance and benefits information, and protection from scams and financial exploitation.",
        "intro": [
            "Managing money is harder when apps have unlabelled buttons, forms time out, phone menus are hard to hear and letters arrive in print you can't read. Many of these barriers can be removed with the right settings, the right provider and the support you're entitled to ask for.",
            "Good financial access means you can check, spend, save and get help with your money independently, and stay protected from scams and from people who would take advantage.",
        ],
        "involves": [
            ("Everyday banking", "Apps, statements, cards and cash machines that work with your access needs."),
            ("Paying safely", "Contactless, phone wallets and security checks that are both accessible and secure."),
            ("Planning", "Budgeting, extra disability-related costs, benefits and insurance."),
            ("Protection", "Spotting scams and financial abuse, and knowing where to report them."),
        ],
        "tools": [
            ("Already on many devices", [
                "Screen readers, large text and voice control in banking apps.",
                "Face or fingerprint login instead of typed passwords.",
                "Payment alerts, card freezing and spending limits in the app.",
                "Phone wallets for tap-to-pay.",
            ]),
            ("Support to ask for", [
                "Statements and letters in large print, braille, audio or accessible PDF.",
                "Extra time, call-backs, relay services or interpreters on calls.",
                "A note of your needs on your account.",
                "Help completing benefits and insurance forms.",
            ]),
            ("Protections and services", [
                "Fraud reimbursement and complaint schemes.",
                "Free benefits calculators and welfare rights advice.",
                "Free debt advice.",
                "Fraud reporting and adult safeguarding services.",
            ]),
        ],
        "check": [
            "Does your banking app work fully with your screen reader, text size or voice control?",
            "Has your bank recorded the formats and support you need?",
            "Have you checked which benefits you might be entitled to?",
            "Is anyone pressuring you about money or controlling your accounts?",
        ],
        "steps": [
            ("Tell your bank", "Explain what you need and ask them to record it on your account."),
            ("Set up safeguards", "Turn on payment alerts and biometric login, and learn how to freeze your card."),
            ("Check your entitlements", "Use a free benefits calculator, and get advice before big changes."),
        ],
        "helpers": [
            ("Your bank or insurer", "Can add accessibility needs and extra support to your account."),
            ("Benefits and debt advisers", "Check entitlements and help with claims, appeals and bills."),
            ("Fraud reporting and safeguarding services", "Take reports of scams and financial abuse."),
        ],
        "note": "Financial rules, limits and benefits differ by country and change over time. This page is general information, not financial or legal advice. If you think you've been scammed, contact your bank straight away.",
    },
    {
        "slug": "emergency-preparedness-and-safety",
        "anchor": "emergency",
        "title": "Emergency preparedness and safety",
        "short": "Emergency & safety",
        "description": "Visual, vibration and audio alerts, accessible evacuation plans, emergency communication cards, inclusive shelters, emergency contacts and backup plans, and assistive technology in power and network failures.",
        "intro": [
            "Conventional warnings and plans often assume everyone can hear a siren, read a screen, use the stairs or manage without power. When they don't fit, disabled people can be the last to know and the hardest hit.",
            "Planning ahead closes many of those gaps: alerts in more than one format, a written evacuation plan, a communication card, people who'll check on you, and backups for the equipment you rely on.",
        ],
        "involves": [
            ("Getting warned", "Alerts you can see, feel or hear, through more than one channel."),
            ("Getting out", "Evacuation routes, helpers and transport that work for you."),
            ("Being understood", "Communication cards and medical information responders can use quickly."),
            ("Keeping going", "Shelters, support networks and power backups for essential equipment."),
        ],
        "tools": [
            ("Already on many devices", [
                "Phone emergency alerts with distinctive sound, vibration and on-screen text.",
                "Medical ID or emergency information visible from the lock screen.",
                "Smartwatch vibration for alerts and alarms.",
                "Offline maps, documents and pre-written messages.",
            ]),
            ("Equipment worth considering", [
                "Strobe or bed-shaker smoke and carbon monoxide alarms.",
                "Battery or wind-up radio and spare batteries.",
                "Battery power stations or solar chargers for devices.",
                "A backup mobility aid where possible.",
            ]),
            ("Registers and services", [
                "UK emergencySMS (text 999) and Priority Services Registers.",
                "US text-to-911 where available, and utility medical programs.",
                "Personal evacuation plans at home, work and school.",
                "Free home fire safety visits from fire services.",
            ]),
        ],
        "check": [
            "Are emergency alerts switched on, and do they reach you in a format you notice?",
            "Do you have a written plan for getting out of home and work?",
            "Who will check on you, and do they know your plan?",
            "What do you rely on that needs power, and what's the backup for each?",
        ],
        "steps": [
            ("Switch on alerts", "Check your phone's emergency alert settings and add a second warning channel."),
            ("Write a one-page plan", "Routes, helpers, equipment, medicines, and how you communicate."),
            ("Plan for no power", "Work out backups for essential equipment, phones and alarms."),
        ],
        "helpers": [
            ("Local emergency management or civil protection", "Know local risks, shelters and evacuation transport."),
            ("Fire and rescue services", "Offer home safety visits and advice on alarms and evacuation."),
            ("Utilities, telecare and phone providers", "Offer priority support and power-cut backups."),
        ],
        "note": "Alert systems, rules and services differ by country and change over time. This page is general information, not professional safety advice. In an emergency, call 911 (US), 999 (UK) or 112 (EU).",
    },
    {
        "slug": "sensory-friendly-environments",
        "anchor": "sensory",
        "title": "Sensory-friendly environments",
        "short": "Sensory-friendly spaces",
        "description": "Sensory overload and triggers, noise reduction, lighting and visual sensitivity, sensory-friendly public spaces, quiet rooms, and calmer homes and workplaces.",
        "intro": [
            "Buzzing lights, echoing rooms, crowds, strong smells and constant noise can drain energy, cause pain or make a place impossible to use. For many people, the environment decides whether they can take part.",
            "Sensory needs differ: some people are over-sensitive, some under-sensitive, and many are both. The aim is control: being able to dim, quieten, step away or recover when you need to.",
        ],
        "involves": [
            ("Overload", "Knowing your triggers, early warning signs and what helps you recover."),
            ("Sound and light", "Tools and settings that block, soften or replace what's too much."),
            ("Public spaces", "Quieter hours, sensory maps, relaxed events and calm spaces."),
            ("Home and work", "Changes you can make yourself, and adjustments you can ask for."),
        ],
        "tools": [
            ("Already on many devices", [
                "Focus and do-not-disturb modes.",
                "Built-in background sounds such as white noise or rain.",
                "Dark mode, reduce motion and colour filters.",
                "Smart bulbs you can dim by voice or app.",
            ]),
            ("Things worth trying", [
                "Noise-cancelling headphones, filtered earplugs or ear defenders.",
                "Warm, dimmable, flicker-free lighting and tinted glasses.",
                "Soft furnishings and acoustic panels to reduce echo.",
                "Weighted items or fidgets if they help you.",
            ]),
            ("Support to ask for", [
                "A quieter desk or a quiet space at work.",
                "Changes to lighting and noise as reasonable adjustments.",
                "Quiet hours, sensory maps and relaxed performances at venues.",
                "Occupational therapy assessment of sensory needs.",
            ]),
        ],
        "check": [
            "Which places and times leave you most drained, and why?",
            "Can you control the light and sound where you spend most time?",
            "Is there somewhere you can step away to when it's too much?",
            "Have you asked your employer or school for sensory adjustments?",
        ],
        "steps": [
            ("Notice your triggers", "Keep a short note of what overwhelms you and what helps."),
            ("Change one thing", "Swap a bulb, move a desk, or add headphones or a quiet corner."),
            ("Ask for adjustments", "Explain what helps and request changes at work, school or venues."),
        ],
        "helpers": [
            ("Occupational therapists", "Assess sensory needs and suggest practical changes."),
            ("Employers and occupational health", "Arrange reasonable adjustments at work."),
            ("Disability and condition organisations", "Share guidance and support sensory-friendly venues."),
        ],
        "note": "Sensory needs differ from person to person, and laws differ by country. This page is general information, not medical or legal advice. If light or sound sensitivity is new or getting worse, talk to a health professional.",
    },
    {
        "slug": "digital-accessibility-and-online-services",
        "anchor": "digital",
        "title": "Digital accessibility and online services",
        "short": "Digital accessibility",
        "description": "Accessible websites and apps, WCAG standards, government portals and online applications, captions, transcripts and alt text, keyboard and screen-reader access, and AI tools and their limits.",
        "intro": [
            "Benefits, banking, healthcare, study, work and shopping increasingly happen online. When a website or app can't be used with a keyboard, a screen reader, captions or larger text, it locks people out of services they need.",
            "The Web Content Accessibility Guidelines (WCAG) set the shared standard, and public services in the US, UK and EU have legal duties to meet it. Knowing what good looks like helps you ask for it, report problems, or build it.",
        ],
        "involves": [
            ("Design", "Contrast, readable text, clear structure and forms that explain themselves."),
            ("Standards and law", "WCAG level AA and the laws that require it for public services."),
            ("Media", "Captions, transcripts, audio description and image descriptions."),
            ("Access methods", "Keyboard, screen readers, voice control, and where AI helps or falls short."),
        ],
        "tools": [
            ("Already on many devices", [
                "Screen readers: VoiceOver, TalkBack and Narrator.",
                "Zoom, text size, contrast and reduce-motion settings.",
                "Live captions and voice control.",
                "AI image description in camera and accessibility apps.",
            ]),
            ("Things to look for on a service", [
                "An accessibility statement with a contact for problems.",
                "Full keyboard access with a visible focus indicator.",
                "Accurate captions and transcripts for video and audio.",
                "Another way to complete a task if the online route fails.",
            ]),
            ("For people who build services", [
                "WCAG 2.2 level AA as the target.",
                "W3C Easy Checks and automated checkers as a start.",
                "Testing with disabled users and assistive technology.",
                "Human review of AI-generated captions and alt text.",
            ]),
        ],
        "check": [
            "Can you complete the task using only a keyboard, or with your screen reader?",
            "Do videos have accurate captions, and images useful descriptions?",
            "Does the service have an accessibility statement and a way to report problems?",
            "Is a tool claiming instant, automatic compliance?",
        ],
        "steps": [
            ("Find the statement", "Look for the accessibility statement and contact details, usually in the footer."),
            ("Report the barrier", "Say what you tried, what failed and what technology you use."),
            ("Ask for another way", "Request a phone, paper or in-person route, and escalate if needed."),
        ],
        "helpers": [
            ("Service accessibility contacts", "The first place to report a digital barrier."),
            ("Equality and enforcement bodies", "Handle complaints when services don't respond."),
            ("Assistive technology specialists", "Help you set up screen readers, magnifiers and voice control."),
        ],
        "note": "Laws, deadlines and standards differ by country and change over time. This page is general information, not legal advice.",
    },
]

# Long-form guides: body HTML lives in scripts/guides/<slug>.html.
# "topic" links the guide from that topic page.
GUIDES = [
    {
        "slug": "hearing-and-technology",
        "topic": "hearing", "published": "2026-12-05", "updated": "2026-12-06",
        "title": "How to overcome hearing barriers with technology",
        "description": "A detailed, step-by-step guide for deaf and hard-of-hearing people to overcoming everyday barriers with technology: captions, relay, emergency text, hearing aids, cochlear implants, assistive listening and visual alerts.",
    },
    {
        "slug": "accessible-work-and-employment",
        "topic": "work-and-employment", "published": "2026-12-09", "updated": "2026-12-10",
        "title": "Accessible work and employment: your rights, adjustments and tools",
        "description": "A detailed, sourced guide to remote and hybrid work, reasonable adjustments, accessible recruitment and interviews, assistive technology for office work, self-employment, and disclosing a disability at work.",
    },
    {
        "slug": "accessible-education-and-learning",
        "topic": "education-and-learning", "published": "2026-12-09", "updated": "2026-12-09",
        "title": "Accessible education and learning: tools, exams and your rights",
        "description": "A detailed, sourced guide to accessible online learning, screen readers, captions and digital textbooks, alternative exam arrangements, flexible and self-paced study, note-taking tools and classroom accommodations.",
    },
    {
        "slug": "accessible-travel-and-transportation",
        "topic": "travel-and-transportation", "published": "2026-12-09", "updated": "2026-12-09",
        "title": "Accessible travel and transportation: planning, assistance and your rights",
        "description": "A detailed, sourced guide to accessible buses, trains and airports, wheelchair-friendly travel planning, assistance services and priority seating, travel apps, communication cards, and accessible accommodation.",
    },
    {
        "slug": "smart-homes-and-independent-living",
        "topic": "independent-living-and-smart-homes", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Smart homes and independent living: tools, adaptations and funding",
        "description": "A detailed, sourced guide to voice-controlled appliances, smart lighting, locks and security, accessible kitchens and bathrooms, automated reminders and routines, adaptive furniture and home modifications, and affordable or funded assistive devices.",
    },
    {
        "slug": "relationships-social-life-and-inclusion",
        "topic": "relationships-and-social-life", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Relationships, social life and inclusion: connection on your terms",
        "description": "A detailed, sourced guide to building friendships, dating, marriage and relationships, accessible social events, communication differences, social expectations and boundaries, and reducing isolation and exclusion.",
    },
    {
        "slug": "accessible-banking-money-and-benefits",
        "topic": "money-and-financial-services", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Accessible banking, money and benefits: tools, rights and scam protection",
        "description": "A detailed, sourced guide to accessible banking apps, screen-reader-friendly financial services, digital payments and security, budgeting tools, accessible insurance and benefits information, and protection against financial exploitation and scams.",
    },
    {
        "slug": "emergency-preparedness-and-personal-safety",
        "topic": "emergency-preparedness-and-safety", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Emergency preparedness and personal safety: alerts, evacuation and backup plans",
        "description": "A detailed, sourced guide to visual, vibration and audio emergency alerts, accessible evacuation planning, emergency communication cards, disability-inclusive shelters, personal emergency contacts and backup plans, and assistive technology during power and network failures.",
    },
    {
        "slug": "sensory-friendly-spaces-homes-and-workplaces",
        "topic": "sensory-friendly-environments", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Sensory-friendly environments: calmer spaces at home, work and out in public",
        "description": "A detailed, sourced guide to sensory overload and environmental triggers, noise-reduction and sound-management tools, lighting and visual sensitivity, sensory-friendly public spaces, quiet rooms, and creating sensory-friendly homes and workplaces.",
    },
    {
        "slug": "digital-accessibility-websites-apps-and-online-services",
        "topic": "digital-accessibility-and-online-services", "published": "2026-12-10", "updated": "2026-12-10",
        "title": "Digital accessibility: websites, apps and online services that work for everyone",
        "description": "A detailed, sourced guide to accessible website and mobile app design, WCAG standards, accessible government portals and online applications, captions, transcripts and alternative text, keyboard and screen-reader compatibility, and AI-powered accessibility tools and their limitations.",
    },
    {
        "slug": "neurodivergent-minds-tools-and-strategies",
        "topic": "mind-and-learning", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Mind and learning: tools and strategies for ADHD, autism, dyslexia and other neurodivergent minds",
        "description": "A detailed, sourced guide to executive function, time and reminders, reading and writing tools, dyscalculia, sensory needs and burnout, getting assessed, and support at school and work for neurodivergent people.",
    },
    {
        "slug": "memory-and-neurological-changes",
        "topic": "memory-and-neurology", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Memory and neurological changes: prompts, routines, safety and planning ahead",
        "description": "A detailed, sourced guide to external memory systems, step-by-step prompts, medicines, mental fatigue, dementia-friendly homes, getting lost, seizure first aid, and legal and driving planning after stroke, brain injury, dementia, epilepsy and other conditions.",
    },
    {
        "slug": "blind-and-low-vision-tools-mobility-and-rights",
        "topic": "vision", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Blindness and low vision: screen readers, magnification, getting around and your rights",
        "description": "A detailed, sourced guide to screen readers, magnification and display settings, braille, reading print and free libraries, canes, guide dogs and navigation, daily living and money, registration and rights, and living with changing vision.",
    },
    {
        "slug": "hearing-loss-communication-rights-and-protection",
        "topic": "hearing", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Hearing loss in everyday life: communication, sign language, tinnitus and your rights",
        "description": "A detailed, sourced guide to types of hearing loss, hearing tests, communication tactics, deaf awareness, sign languages and interpreters, tinnitus, safe listening, communication access rights, and support for deaf children and families.",
    },
    {
        "slug": "communication-access-aac-and-being-understood",
        "topic": "communication", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Communication access: AAC, speech differences and being understood",
        "description": "A detailed, sourced guide to aphasia, dysarthria, stammering and nonspeaking people, augmentative and alternative communication (AAC), voice and message banking, tips for communication partners, phones and emergencies, and communication rights.",
    },
    {
        "slug": "arms-hands-and-grip-adaptive-tools",
        "topic": "shoulders-arms-and-hands", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Shoulders, arms and hands: adaptive tools for reach, grip and computer access",
        "description": "A detailed, sourced guide to joint protection, kitchen and dressing aids, hands-free phone and computer control, workstation set-up and repetitive strain, living with tremor, upper-limb prosthetics, and getting equipment.",
    },
    {
        "slug": "mobility-aids-wheelchairs-and-getting-around",
        "topic": "spine-and-mobility", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Spine and mobility: walking aids, wheelchairs, seating and getting around",
        "description": "A detailed, sourced guide to choosing and using walking aids, wheelchairs and scooters, funding, seating and pressure care, safe transfers, step-free access, parking and accessible toilets, repairs, and back pain warning signs.",
    },
    {
        "slug": "living-with-chronic-pain-and-fatigue",
        "topic": "energy-and-pain", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Living with chronic pain and fatigue: pacing, tools and getting support",
        "description": "A detailed, sourced guide to chronic pain, ME/CFS, fibromyalgia and long COVID, pacing and energy management, energy-saving tools, pain self-management, post-exertional malaise, flare plans, work and study, and being heard by clinicians.",
    },
    {
        "slug": "lower-limb-walking-feet-and-falls",
        "topic": "hips-legs-and-feet", "published": "2026-12-19", "updated": "2026-12-19",
        "title": "Hips, knees, legs and feet: footwear, orthotics, prosthetics and preventing falls",
        "description": "A detailed, sourced guide to footwear and diabetic foot care, orthotics and braces for foot drop, preventing falls and what to do after a fall, recovering from joint replacement, amputation and prosthetic legs, home changes, and driving.",
    },
]
GUIDE_SRC = Path(__file__).resolve().parent / "guides"

PREFS = """<details class="preferences container" id="preferences"><summary>Reading preferences</summary><div class="preferences-body"><p class="muted">Choose what feels comfortable. Settings are shared with every Waythrough page and saved on this browser when storage is available.</p><noscript><p>These optional controls need JavaScript. All reading content works without it.</p></noscript>
<div class="preference-grid"><fieldset><legend>Color theme</legend><div class="control-row"><button type="button" data-theme-choice="light" aria-pressed="false" disabled>Light</button><button type="button" data-theme-choice="dark" aria-pressed="false" disabled>Dark</button><button type="button" data-theme-choice="system" aria-pressed="true" disabled>Device</button></div></fieldset>
<fieldset><legend>Text size · 100–150%</legend><div class="control-row"><button type="button" id="font-decrease" aria-label="Decrease text size" disabled>A−</button><span id="font-value">100%</span><button type="button" id="font-increase" aria-label="Increase text size" disabled>A+</button><button type="button" id="font-reset" disabled>Reset size</button></div></fieldset>
<fieldset><legend>Reading comfort</legend><div class="control-row"><button type="button" id="contrast" aria-pressed="false" disabled>High contrast</button><button type="button" id="motion" aria-pressed="false" disabled>Reduce motion</button><button type="button" id="spacing" aria-pressed="false" disabled>Comfortable spacing</button></div></fieldset></div>
<p class="status" id="preference-status" role="status" aria-live="polite" aria-atomic="true">A quiet page by design: no animated backgrounds, flashing, or automatic media.</p></div></details>"""

LAST_REVIEWED = "December 2026"
YEAR = "2026"

FOOTER = f"""<!-- footer:start (generated by scripts/build_topics.py) -->
<footer><div class="container">
<div class="footer-inner"><div class="footer-brand"><img class="footer-badge" src="/images/waythrough-badge.png" alt="Waythrough by OCXLY Group: your way through, your power within" width="600" height="600" loading="lazy"><div><div class="brand-name">waythrough <span class="muted">/</span> <small>by OCXLY Group</small></div><p>An everyday field guide to accessibility tools for different bodies, minds, and ways of living.</p></div></div><nav aria-label="OCXLY Group websites"><a href="https://ocxly.com">OCXLY.com ↗</a><a href="https://ocxly.org">OCXLY.org ↗</a><a href="https://eonfy.com">Eonfy ↗</a></nav></div>
<section class="footer-notes" aria-label="Important information">
<div class="footer-note footer-note-medical"><h2>Medical disclaimer</h2><p>Waythrough provides general educational information only. It is not medical, therapeutic, or professional advice, and it does not diagnose, treat, or recommend a particular device, medication, or approach for any individual. Always seek the advice of a qualified health professional about your own situation, including before starting, stopping, or changing any treatment, therapy, or equipment. Never ignore professional advice or delay seeking it because of something you read here.</p></div>
<div class="footer-note footer-note-urgent"><h2>In an emergency</h2><p>This site cannot respond to emergencies. If you or someone else is in immediate danger, call your local emergency number (for example 911 in the US and Canada, 999 in the UK, 112 in the EU, or 000 in Australia). If you are in crisis or thinking about harming yourself, contact emergency services or a local crisis line.</p></div>
<div class="footer-note"><h2>Devices, apps, and safety features</h2><p>Assistive technology, AI descriptions, captions, reminders, and alerts can fail, make mistakes, or stop working without warning. Do not rely on any single tool for navigation, medication, or personal safety. Follow manufacturer instructions and get fitting or training from a qualified professional where appropriate.</p></div>
<div class="footer-note"><h2>No endorsement</h2><p>Mentions of products, features, services, or organizations are examples only, not endorsements. Waythrough is not affiliated with, sponsored by, or paid by any company named. All product names and trademarks belong to their respective owners.</p></div>
<div class="footer-note"><h2>Accuracy and external links</h2><p>Features, names, prices, services, and availability vary by device, software version, and country, and change over time. We aim to keep this guide accurate but cannot guarantee it is complete or current. Links to other websites are provided for convenience; we are not responsible for their content. Content last reviewed: {LAST_REVIEWED}.</p></div>
<div class="footer-note"><h2>Privacy and accessibility</h2><p>This site does not use advertising or tracking cookies. Your reading preferences are stored only in your own browser and are not sent to us. Accessibility is an ongoing commitment: see <a href="/#accessibility-title">how this site is built for different ways of reading</a>.</p></div>
</section>
<p class="footer-legal">© {YEAR} OCXLY Group. Educational information only — not a substitute for professional medical advice, diagnosis, or treatment.</p>
</div></footer>
<!-- footer:end -->"""

# Applied before first paint so saved theme/contrast don't flash.
EARLY = """<script>try{var p=JSON.parse(localStorage.getItem("waythrough-reading-preferences-v1")||"null");if(p){var r=document.documentElement;if(p.theme==="light"||p.theme==="dark")r.setAttribute("data-theme",p.theme);if(p.contrast===true)r.setAttribute("data-contrast","true");if(Number.isFinite(p.font))r.style.setProperty("--scale",Math.min(150,Math.max(100,p.font))+"%");}}catch(e){}</script>"""


def e(t):
    return escape(t, quote=False)


ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Waythrough by OCXLY Group",
       "url": f"{SITE}/", "logo": f"{SITE}/images/waythrough-badge.png"}
REVIEWED_ISO = "2026-12"


def jsonld(data):
    """Return a JSON-LD script tag. '</' is escaped so text can't close the tag."""
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + text.replace("</", "<\\/") + "\n</script>"


def page_schema(path, title, description, crumbs, kind="WebPage", extra=None):
    """Structured data for one page: the page itself plus its breadcrumb trail."""
    url = f"{SITE}{path}"
    node = {"@type": kind, "@id": f"{url}#page", "url": url, "name": title, "headline": title,
            "description": description, "inLanguage": "en", "isPartOf": {"@id": f"{SITE}/#site"},
            "publisher": ORG, "lastReviewed": REVIEWED_ISO,
            "audience": {"@type": "PeopleAudience", "audienceType": "Disabled people, carers and supporters"}}
    if kind == "Article":
        node.pop("lastReviewed")
        node["author"] = ORG
    node.update(extra or {})
    trail = [("Home", "/")] + crumbs
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "item": f"{SITE}{href}"}
        for n, (name, href) in enumerate(trail)]}
    return jsonld({"@graph": [node, bc]})


def shell(path, title, description, body, schema=""):
    """Wrap page body HTML in the shared head, header, reading controls and footer."""
    url = f"{SITE}{path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<meta name="description" content="{escape(description)}">
<title>{e(title)} · Waythrough</title>
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Waythrough">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)} · Waythrough">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="https://waythrough.ocxly.org/images/waythrough-social.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="1200">
<meta property="og:image:alt" content="Waythrough by OCXLY Group logo: a path leading toward a rising sun">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#012753">
<link rel="stylesheet" href="/waythrough.css">
{schema}
{EARLY}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header><div class="container header-inner">
<a class="brand" href="/" aria-label="Waythrough by OCXLY Group, home"><img class="brand-icon" src="/images/waythrough-icon-96.png" alt="" width="48" height="48"><img class="print-logo" src="/images/waythrough-logo-horizontal.png" alt="" width="1200" height="396"><span><span class="brand-name">waythrough</span><small>BY OCXLY GROUP</small></span></a>
<nav aria-label="Main navigation"><a href="/">Home</a><a href="/#tools">All topics</a><a href="#preferences">Reading preferences</a></nav>
</div></header>
<main id="main" tabindex="-1">
{body}</main>
{FOOTER}
<script src="/waythrough.js"></script>
</body>
</html>
"""


def page(i, t):
    n = f"{i + 1:02d}"
    prev_t = TOPICS[i - 1] if i > 0 else None
    next_t = TOPICS[i + 1] if i + 1 < len(TOPICS) else None
    involves = "".join(f'<article class="value"><h3>{e(h)}</h3><p>{e(p)}</p></article>' for h, p in t["involves"])
    tools = "".join(
        f'<div class="tool-card"><h4>{e(h)}</h4><ul>' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></div>"
        for h, items in t["tools"]
    )
    check = "".join(f"<li>{e(x)}</li>" for x in t["check"])
    steps = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["steps"])
    helpers = "".join(f'<div class="helper"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["helpers"])
    intro = "".join(f'<p class="lead">{e(p)}</p>' for p in t["intro"])
    # Optional sections: sourced key facts and common questions
    facts = ""
    if t.get("facts"):
        items = "".join(f'<li>{e(x)} <span class="muted">Source: <a href="{escape(u)}">{e(src)}</a>.</span></li>' for x, src, u in t["facts"])
        facts = f"""<section class="container page-section" id="facts" tabindex="-1" aria-labelledby="facts-title">
<h2 id="facts-title">Key facts</h2>
<p>Checked against the sources named, {LAST_REVIEWED}. Figures and rules change; check them again before relying on them.</p>
<ul class="checklist sources">{items}</ul>
</section>
"""
    faq = ""
    if t.get("faq"):
        qa = "".join(f'<div class="helper"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in t["faq"])
        faq = f"""<section class="container page-section" id="faq" tabindex="-1" aria-labelledby="faq-title">
<h2 id="faq-title">Common questions</h2>
<div class="helpers">{qa}</div>
</section>
"""
    extra_chips = ('<a class="chip" href="#facts">Key facts</a>' if facts else "") + ('<a class="chip" href="#faq">Common questions</a>' if faq else "")
    guide_links = "".join(
        f'<aside class="callout"><p class="eyebrow">In-depth guide</p><h3><a href="/guides/{g["slug"]}">{e(g["title"])} →</a></h3><p>{e(g["description"])}</p></aside>'
        for g in GUIDES if g.get("topic") == t["slug"]
    )
    pager = '<nav class="pager container" aria-label="Topic navigation">'
    if prev_t:
        pager += f'<a class="prev" href="/topics/{prev_t["slug"]}"><small>← Previous · {TOPICS.index(prev_t) + 1:02d}</small>{e(prev_t["title"])}</a>'
    else:
        pager += '<a class="prev" href="/#tools"><small>← Back</small>All topics</a>'
    if next_t:
        pager += f'<a class="next" href="/topics/{next_t["slug"]}"><small>Next · {TOPICS.index(next_t) + 1:02d} →</small>{e(next_t["title"])}</a>'
    else:
        pager += '<a class="next" href="/#getting-started"><small>Next →</small>Getting started</a>'
    pager += "</nav>"

    body = f"""<section class="page-hero container" aria-labelledby="page-title">
<p class="breadcrumb"><a href="/#tools">All topics</a> / Topic {n}</p>
<p class="eyebrow">An everyday field guide</p>
<span class="number" aria-hidden="true">{n}</span>
<h1 id="page-title">{e(t['title'])}</h1>
{intro}
<nav class="chips" aria-label="On this page"><a class="chip" href="#involves">What it can involve</a><a class="chip" href="#tools">Tools to explore</a><a class="chip" href="#choose">Before you choose</a><a class="chip" href="#start">Try one thing</a><a class="chip" href="#help">Who can help</a>{extra_chips}</nav>
</section>
{PREFS}
<section class="container page-section" id="involves" tabindex="-1" aria-labelledby="involves-title">
<h2 id="involves-title">What it can involve</h2>
<p>Everyone's experience is different. You might recognize some of these, all of them, or none.</p>
<div class="cards">{involves}</div>
</section>
<section class="container page-section" id="tools" tabindex="-1" aria-labelledby="tools-title">
<h2 id="tools-title">Tools to explore</h2>
<p>Start with what you already have. Feature names vary by device and software version.</p>
<div class="tool-grid">{tools}</div>
{guide_links}</section>
<section class="container page-section" id="choose" tabindex="-1" aria-labelledby="choose-title">
<h2 id="choose-title">Before you choose</h2>
<ul class="checklist">{check}</ul>
<p class="note">Costs, availability, compatibility, and suitability vary. Before paying, check trial options, ongoing fees, privacy settings, repair support, and whether a tool works with what you already use. A simple or free option may be the best fit.</p>
</section>
<section class="container page-section start" id="start" tabindex="-1" aria-labelledby="start-title">
<p class="eyebrow">Start small. Stay in charge.</p>
<h2 id="start-title">Try one thing</h2>
<ol class="steps">{steps}</ol>
</section>
<section class="container page-section" id="help" tabindex="-1" aria-labelledby="help-title">
<h2 id="help-title">Who can help</h2>
<p>Support is optional and on your terms. Names and availability of services vary by country and region.</p>
<div class="helpers">{helpers}</div>
<p class="note" style="margin-top:2rem">{e(t['note'])}</p>
</section>
{facts}{faq}{pager}
"""
    path = f"/topics/{t['slug']}"
    schema = page_schema(path, t["title"], t["description"], [("All topics", "/#tools"), (t["title"], path)],
                         extra={"about": {"@type": "Thing", "name": f"{t['title']} accessibility"}})
    return shell(path, t["title"], t["description"], body, schema)


def write_sitemap():
    urls = [f"{SITE}/"] + [f"{SITE}/topics/{t['slug']}" for t in TOPICS] + [f"{SITE}/guides/{g['slug']}" for g in GUIDES]
    body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    (PUBLIC / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}</urlset>\n",
        encoding="utf-8",
    )
    print(f"sitemap.xml ({len(urls)} URLs)")


def home_schema():
    site = {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "Waythrough",
            "alternateName": "Waythrough by OCXLY Group", "inLanguage": "en", "publisher": {"@id": f"{SITE}/#org"},
            "description": "Free, plain-language guides to everyday accessibility tools and adaptive technology "
                           "for disabled people and their supporters."}
    items = [(t["title"], f"/topics/{t['slug']}") for t in TOPICS] + [(g["title"], f"/guides/{g['slug']}") for g in GUIDES]
    lst = {"@type": "ItemList", "name": "Waythrough accessibility guides", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "url": f"{SITE}{href}"} for n, (name, href) in enumerate(items)]}
    return ("<!-- jsonld:start (generated by scripts/build_topics.py) -->\n"
            + jsonld({"@graph": [ORG, site, lst]}) + "\n<!-- jsonld:end -->")


def sync_home_schema(path):
    """Insert or refresh the homepage structured data just before </head>."""
    html = path.read_text(encoding="utf-8")
    a, b = "<!-- jsonld:start", "<!-- jsonld:end -->"
    if a in html:
        i, j = html.index(a), html.index(b) + len(b)
        html = html[:i] + home_schema() + html[j:]
    else:
        html = html.replace("</head>", home_schema() + "\n</head>", 1)
    path.write_text(html, encoding="utf-8")
    print(f"structured data synced: {path.name}")


def write_llms_txt():
    """Plain-text site map for AI assistants and crawlers (llmstxt.org format)."""
    lines = ["# Waythrough", "",
             "> Free, plain-language guides from OCXLY Group to everyday accessibility tools, adaptive technology "
             "and practical strategies for disabled people, people with long-term conditions, and the people who support them.",
             "",
             "Waythrough is educational information, not medical advice. It does not diagnose or treat any condition. "
             f"Content last reviewed {LAST_REVIEWED}. Each topic page lists practical tools, a self-check, next steps and who can help.",
             "", "## In-depth guides", ""]
    lines += [f"- [{g['title']}]({SITE}/guides/{g['slug']}): {g['description']}" for g in GUIDES]
    lines += ["", "## Topics", ""]
    lines += [f"- [{t['title']}]({SITE}/topics/{t['slug']}): {t['description']}" for t in TOPICS]
    lines += ["", "## Optional", "", f"- [Home]({SITE}/): overview of all topics and reading preferences",
              f"- [Sitemap]({SITE}/sitemap.xml)", ""]
    (PUBLIC / "llms.txt").write_text("\n".join(lines), encoding="utf-8")
    print("llms.txt")


def sync_footer(path):
    """Replace the generated footer block in a hand-written page."""
    html = path.read_text(encoding="utf-8")
    a, b = "<!-- footer:start", "<!-- footer:end -->"
    if a in html:
        i, j = html.index(a), html.index(b) + len(b)
        html = html[:i] + FOOTER + html[j:]
    elif "<footer>" in html:
        i, j = html.index("<footer>"), html.index("</footer>") + len("</footer>")
        html = html[:i] + FOOTER + html[j:]
    else:
        html = html.replace("</main>", "</main>\n" + FOOTER, 1)
    path.write_text(html, encoding="utf-8")
    print(f"footer synced: {path.name}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    keep = set()
    for i, t in enumerate(TOPICS):
        name = f"{t['slug']}.html"
        (OUT / name).write_text(page(i, t), encoding="utf-8")
        keep.add(name)
        print(f"topics/{name}")
    # Remove pages for topics that were renamed or deleted
    for old in OUT.glob("*.html"):
        if old.name not in keep:
            old.unlink()
            print(f"removed topics/{old.name}")
    gdir = PUBLIC / "guides"
    gdir.mkdir(parents=True, exist_ok=True)
    gkeep = set()
    for g in GUIDES:
        name = f"{g['slug']}.html"
        body = (GUIDE_SRC / name).read_text(encoding="utf-8")
        # Reading preferences go straight after the hero, as on topic pages
        hero_end = body.index("</section>") + len("</section>")
        body = body[:hero_end] + "\n" + PREFS + body[hero_end:]
        path = f"/guides/{g['slug']}"
        topic = next(t for t in TOPICS if t["slug"] == g["topic"])
        schema = page_schema(path, g["title"], g["description"],
                             [("All topics", "/#tools"), (topic["title"], f"/topics/{topic['slug']}"), (g["title"], path)],
                             kind="Article", extra={"datePublished": g["published"], "dateModified": g["updated"],
                                                    "about": {"@type": "Thing", "name": f"{topic['title']} accessibility"}})
        (gdir / name).write_text(shell(path, g["title"], g["description"], body, schema), encoding="utf-8")
        gkeep.add(name)
        print(f"guides/{name}")
    for old in gdir.glob("*.html"):
        if old.name not in gkeep:
            old.unlink()
            print(f"removed guides/{old.name}")
    write_sitemap()
    write_llms_txt()
    sync_footer(PUBLIC / "index.html")
    sync_footer(PUBLIC / "404.html")
    sync_home_schema(PUBLIC / "index.html")


if __name__ == "__main__":
    main()
