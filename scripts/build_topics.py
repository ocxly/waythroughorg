#!/usr/bin/env python3
"""Generate the nine Waythrough topic pages into public/topics/, plus long-form guides from scripts/guides/ into public/guides/, and public/sitemap.xml.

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
        ],
        "tools": [
            ("Already on many devices", [
                "Text-to-speech to listen to web pages, documents and messages (often called Spoken Content, Select to Speak or Read Aloud).",
                "Dictation and speech-to-text to capture ideas without typing.",
                "Focus modes and notification controls to quiet interruptions on your terms.",
                "Reader views that strip clutter from web pages, with adjustable font, spacing and colors.",
            ]),
            ("Low-tech and everyday", [
                "Visual checklists, sticky notes or a whiteboard for steps you can see at a glance.",
                "Noise-reducing headphones, ear defenders or sunglasses for sensory comfort.",
                "Body doubling: working alongside someone, in person or online, for gentle structure.",
                "Colored overlays or tinted paper, if they feel more comfortable to read from.",
            ]),
            ("Specialist options", [
                "Mind-mapping and visual planning software for organizing ideas.",
                "Dyslexia-friendly reading and writing tools with word prediction and spell support.",
                "Augmentative and alternative communication (AAC) for times when speaking is hard or not possible.",
                "Visual timers that show time passing, used only if they reduce pressure rather than add it.",
            ]),
        ],
        "check": [
            "Does it reduce effort, or add another thing to manage?",
            "Can you turn off streaks, badges, alerts and sounds you don't want?",
            "Does it work across the devices you already use?",
            "Is there a free trial, and is it easy to cancel?",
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
        ],
        "note": "Diagnosis can open doors to support, but you don't need a label to try a tool that helps. Individual experiences vary widely.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "A single shared calendar with alerts, so plans live in one place.",
                "Voice assistants for quick reminders: \"remind me at 3pm to call the pharmacy\".",
                "Simplified home screens or modes with fewer, larger options (for example Assistive Access on Apple devices).",
                "Photo albums labelled with names, places and dates.",
            ]),
            ("Low-tech and everyday", [
                "A wall calendar or whiteboard in a spot you pass every day.",
                "A notebook kept in the same place, for notes from calls and appointments.",
                "Labelled cupboards and drawers, using words or pictures.",
                "A daily routine card showing the usual order of the day.",
            ]),
            ("Specialist options", [
                "Step-by-step prompting apps that guide routines with words, photos or audio.",
                "Automatic pill dispensers that unlock doses at set times.",
                "Locator tags for keys, wallets and bags.",
                "Seizure-alert devices, chosen with advice from your neurology team.",
            ]),
        ],
        "check": [
            "Is it simple enough to use on a tired or difficult day?",
            "Who else, if anyone, can see or change your reminders and information?",
            "What happens if the battery dies or the internet drops?",
            "Can a trusted person help set it up and keep it updated, if you want that?",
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
        ],
        "note": "Reminders can fail or be dismissed, and they do not confirm that a dose was taken. They are not a substitute for clinical advice.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Screen readers: VoiceOver (Apple), TalkBack (Android) and Narrator (Windows).",
                "Zoom, magnifier and larger text settings.",
                "Dark mode, color filters, increased contrast and reduced transparency.",
                "Camera-based magnifier apps for reading menus, labels and post.",
            ]),
            ("Low-tech and everyday", [
                "Good task lighting and anti-glare filters or tinted glasses.",
                "Tactile bump dots and high-contrast tape on appliances and steps.",
                "Bold-lined paper and thick black pens.",
                "A white cane or guide dog, with orientation and mobility training.",
            ]),
            ("Specialist options", [
                "Refreshable braille displays that work with phones and computers.",
                "Desktop video magnifiers (CCTVs) for reading print and handwriting.",
                "OCR and AI description apps that read printed text or describe scenes.",
                "Talking devices such as scales, thermometers and labelling systems.",
            ]),
        ],
        "check": [
            "Does it work with the screen reader or magnifier you already use?",
            "Can you set it up independently, or will you need help the first time?",
            "Is there training available, especially for braille or screen readers?",
            "How does it perform in the lighting where you'll actually use it?",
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
        ],
        "note": "AI descriptions and OCR can be wrong. Do not use them as your sole navigation or safety guide.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Live captions for calls, videos and audio (Live Caption on Android, Live Captions on Apple devices and Windows).",
                "Sound recognition that alerts you to alarms, doorbells or a baby crying.",
                "Flash or vibration for notifications.",
                "Video calls for sign-language conversations, and text-based messaging.",
            ]),
            ("Low-tech and everyday", [
                "Choosing seats with a clear view of faces and away from noise.",
                "Asking speakers to face you, rephrase rather than repeat, and share notes.",
                "A notepad or phone notes app for quick written exchanges.",
                "Agreeing simple signs or gestures with family and friends.",
            ]),
            ("Specialist options", [
                "Hearing aids and cochlear implants, with individual professional support.",
                "Hearing loops and personal FM or Bluetooth microphones.",
                "Vibrating or flashing alarm clocks, smoke alarms and doorbells.",
                "Professional sign-language interpreters and live human captioning (CART).",
            ]),
        ],
        "check": [
            "Does it connect to your hearing aids, implant or phone?",
            "How accurate are the captions in the accents and settings you'll use them in?",
            "Will it alert you while you're asleep, if that matters for safety?",
            "Can you book qualified interpreters, and who pays for them in that setting?",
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
        ],
        "note": "Automatic captions can miss words and meaning. They do not replace requested sign-language access or a qualified interpreter.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Text-to-speech apps for typing and speaking messages aloud.",
                "Saved phrases and keyboard shortcuts for things you say often.",
                "Voice banking or personal voice features that create a synthetic voice from recordings of your own.",
                "Messaging and video calls with live captions for the other person.",
            ]),
            ("Low-tech and everyday", [
                "Communication boards with letters, words, symbols or photos.",
                "A pen and pad, or a card explaining how best to communicate with you.",
                "Yes/no cards and pointing to choices.",
                "Agreeing signals with family and close friends.",
            ]),
            ("Specialist options", [
                "Dedicated AAC apps and devices with symbol or text vocabularies.",
                "Eye-gaze access for selecting words by looking at them.",
                "Switches that let a small movement select from a scanning menu.",
                "Message banking: recording your own phrases to use later.",
            ]),
        ],
        "check": [
            "Can the vocabulary grow and change with you?",
            "Can it be used quickly enough for everyday conversation?",
            "Is the voice one you are comfortable with?",
            "Is there a low-tech backup for when a device needs charging or breaks?",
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
        ],
        "note": "If a progressive condition may affect your speech, ask about voice and message banking early, while recording is easier.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Voice control to navigate, type and run commands (Voice Control on Apple, Voice Access on Android and Windows).",
                "Touch accommodations: adjust hold duration, ignore repeated touches, or use a single tap.",
                "Sticky keys, slow keys and keyboard shortcuts.",
                "On-screen shortcuts such as AssistiveTouch or the Accessibility Menu.",
            ]),
            ("Low-tech and everyday", [
                "Wide-grip cutlery, pens and kitchen tools.",
                "Jar openers, tap turners and key turners.",
                "Dressing aids such as button hooks, zip pulls and long-handled shoehorns.",
                "Non-slip mats to hold items steady.",
            ]),
            ("Specialist options", [
                "Switch access to control devices with one or two simple movements.",
                "Adaptive keyboards, keyguards, trackballs and head or mouth pointers.",
                "Arm supports and mounts for phones and tablets.",
                "Prosthetics as optional, individualized tools, not a requirement for independence or belonging.",
            ]),
        ],
        "check": [
            "Does it reduce pain and effort, or move the strain somewhere else?",
            "Can it be positioned where you can actually reach it?",
            "How does it work when you're tired, or on a bad pain day?",
            "Can you try it before buying?",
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
        ],
        "note": "Fit, positioning, fatigue and the environment matter as much as a feature list.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Voice assistants and smart-home apps to control lights, heating and plugs.",
                "Switch control and voice control for phones and computers.",
                "Maps with wheelchair-accessible route options, where available.",
                "Phone mounts that attach to wheelchairs or beds.",
            ]),
            ("Low-tech and everyday", [
                "Grab rails, reachers and lever-style handles.",
                "Portable ramps and threshold ramps.",
                "Transfer boards and turning aids.",
                "Rearranging rooms to keep everyday items within reach.",
            ]),
            ("Specialist options", [
                "Manual and powered wheelchairs, with individually assessed seating.",
                "Pressure-relief cushions and mattresses.",
                "Environmental control systems for doors, windows, beds and TVs.",
                "Hoists, standing frames and wheelchair-accessible vehicles.",
            ]),
        ],
        "check": [
            "Has your seating been assessed by someone qualified?",
            "Will it fit through your doors, into your car and onto transport you use?",
            "Who repairs it, and how quickly, if it breaks?",
            "What's the backup if a powered device or smart control fails?",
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
        ],
        "note": "Map access information can be outdated. Check important details with the venue or transport provider and plan alternatives where possible.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Calendar blocks for rest, scheduled as seriously as appointments.",
                "Online shopping, banking and appointments to save trips.",
                "Smart-home controls for lights and heating from bed or sofa.",
                "Notes or symptom diaries, if tracking helps rather than adds worry.",
            ]),
            ("Low-tech and everyday", [
                "A perching stool for kitchen tasks and washing.",
                "Heat packs, supportive pillows and comfortable seating.",
                "Splitting tasks into smaller pieces across the day or week.",
                "A \"bad day\" plan: easy meals, a short to-do list and who to call.",
            ]),
            ("Specialist options", [
                "Pacing apps that estimate activity load (heart-rate based pacing is used by some people with ME/CFS and long COVID).",
                "Mobility aids such as a wheelchair or scooter for longer distances, to save energy.",
                "TENS machines, used as advised by a clinician.",
                "Optional wearables that record trends you may choose to discuss with a clinician.",
            ]),
        ],
        "check": [
            "Does it save energy, or cost energy to use and maintain?",
            "Can you turn off goals, streaks and prompts to do more?",
            "Will it work on your worst days, not just your better ones?",
            "Who sees the health data it collects?",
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
        ],
        "note": "Wearables do not diagnose conditions. Tracking is optional, and no app should pressure you to exercise, push through symptoms, or meet someone else's targets.",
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
        ],
        "tools": [
            ("Already on many devices", [
                "Fall detection on some phones and watches, with emergency contacts set up.",
                "Maps and transport apps with step-free route options, where available.",
                "Ride-booking and transport apps that let you request accessible vehicles or assistance.",
                "Voice assistants to call someone without reaching the phone.",
            ]),
            ("Low-tech and everyday", [
                "Walking sticks, crutches, frames and rollators with seats.",
                "Stair rails on both sides, and good lighting on stairs.",
                "Removing trip hazards like loose rugs and trailing cables.",
                "Supportive footwear and long-handled sponges or sock aids.",
            ]),
            ("Specialist options", [
                "Ankle-foot orthoses (AFOs) and custom insoles.",
                "Prostheses, including activity-specific or microprocessor knees.",
                "Wheelchairs or scooters for longer distances.",
                "Stairlifts, through-floor lifts and level-access showers.",
            ]),
        ],
        "check": [
            "Has the aid been set to the right height or fitted by someone qualified?",
            "Will it work on the surfaces, slopes and stairs you actually face?",
            "Can it fold or fit into your car or onto public transport?",
            "Who contacts help after a fall alert, and do they know what to do?",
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
        ],
        "note": "Fall alerts can miss a fall or trigger by mistake. Battery, signal, setup and available responders affect whether help can be reached.",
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
]
GUIDE_SRC = Path(__file__).resolve().parent / "guides"

PREFS = """<details class="preferences container" id="preferences"><summary>Reading preferences</summary><div class="preferences-body"><p class="muted">Choose what feels comfortable. Settings are shared with every Waythrough page and saved on this browser when storage is available.</p><noscript><p>These optional controls need JavaScript. All reading content works without it.</p></noscript>
<div class="preference-grid"><fieldset><legend>Color theme</legend><div class="control-row"><button type="button" data-theme-choice="light" aria-pressed="false" disabled>Light</button><button type="button" data-theme-choice="dark" aria-pressed="false" disabled>Dark</button><button type="button" data-theme-choice="system" aria-pressed="true" disabled>Device</button></div></fieldset>
<fieldset><legend>Text size · 100–150%</legend><div class="control-row"><button type="button" id="font-decrease" aria-label="Decrease text size" disabled>A−</button><span id="font-value">100%</span><button type="button" id="font-increase" aria-label="Increase text size" disabled>A+</button><button type="button" id="font-reset" disabled>Reset size</button></div></fieldset>
<fieldset><legend>Reading comfort</legend><div class="control-row"><button type="button" id="contrast" aria-pressed="false" disabled>High contrast</button><button type="button" id="motion" aria-pressed="false" disabled>Reduce motion</button><button type="button" id="spacing" aria-pressed="false" disabled>Comfortable spacing</button></div></fieldset></div>
<p class="status" id="preference-status" role="status" aria-live="polite" aria-atomic="true">A quiet page by design: no animated backgrounds, flashing, or automatic media.</p></div></details>"""

LAST_REVIEWED = "November 2026"
YEAR = "2026"

FOOTER = f"""<!-- footer:start (generated by scripts/build_topics.py) -->
<footer><div class="container">
<div class="footer-inner"><div class="footer-brand"><img class="footer-badge" src="/images/waythrough-badge.png" alt="Waythrough by OCXLY Group: your way through, your power within" width="600" height="600" loading="lazy"><div><div class="brand-name">waythrough <span class="muted">/</span> <small>by OCXLY Group</small></div><p>An everyday field guide to accessibility tools for different bodies, minds, and ways of living.</p></div></div><nav aria-label="OCXLY Group websites"><a href="https://ocxly.com">OCXLY.com ↗</a><a href="https://ocxly.org">OCXLY.org ↗</a></nav></div>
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
REVIEWED_ISO = "2026-11"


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
<nav class="chips" aria-label="On this page"><a class="chip" href="#involves">What it can involve</a><a class="chip" href="#tools">Tools to explore</a><a class="chip" href="#choose">Before you choose</a><a class="chip" href="#start">Try one thing</a><a class="chip" href="#help">Who can help</a></nav>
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
{pager}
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
