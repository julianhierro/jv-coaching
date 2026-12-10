#!/usr/bin/env python3
"""Builds index.html for coaching.jackedvegans.com.
All copy is verbatim from info.jackedvegan.com/jacked-vegans-fitness-coaching-page.
Run: python3 build.py"""
import hashlib, html, json, os
import media as M

HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://jv-intake.julianhierro.workers.dev'
CAL = 'https://info.jackedvegans.com/calendar'
PIXEL = '204321034720342'
VIM = json.load(open(os.path.join(HERE, 'vimeo.json')))
DEAD_VIDEOS = {'500864063'}  # 404 on Vimeo (already broken on the old page)

e = lambda s: html.escape(s, quote=True)
def local(u): return 'assets/img/' + hashlib.md5(u.encode()).hexdigest()[:10] + '.webp'

def dedupe(urls, seen):
    out = []
    for u in urls:
        k = os.path.getsize(os.path.join(HERE, local(u)))
        if u in seen or k in seen: continue
        seen.add(u); seen.add(k); out.append(u)
    return out
SEEN = set()

def imgs(urls, cls='ph'):
    return ''.join(f'<img class="{cls}" src="{local(u)}" alt="" loading="lazy" decoding="async">' for u in urls)

def vimeo_grid(items):
    out = []
    for v in items:
        vid, h = v.split(':')
        if vid in DEAD_VIDEOS: continue
        meta = VIM[vid]
        src = f'https://player.vimeo.com/video/{vid}?' + (f'h={h}&' if h else '') + 'autoplay=1&title=0&byline=0&portrait=0'
        out.append(f'<div class="vframe"><button class="vfac" data-src="{e(src)}" aria-label="Play video">'
                   f'<img src="{e(meta["thumb"])}" alt="" loading="lazy"><span class="vplay"></span></button></div>')
    return '<div class="vgrid">' + ''.join(out) + '</div>'

FAQ = [
 ("Will this work for me if I’m over 50 years old? ", ["Yes! We’ve had many jacked vegan members who are over 50 that have gotten great results. So if you're over 50 we can help you reach your goals!"]),
 ("Do you guys offer nutrition only coaching?", ["Yes! We do have nutrition only packages."]),
 ("Can you help me transition to veganism?", ["Absolutely, we’ve had lots of previous meat-eating clients that went vegan WITH us. For example, Ramien (the jacked guy above) went fully vegan with our guidance. And we have many similar stories. "]),
 ("Do I need to be fully vegan to do this?", ["Nope. Some of our clients are vegetarian, and some of them still eat some animal products. "]),
 ("Does this work if I'm in menopause?", ["Yes! We've helped many women in their menopause. In fact, one of our clients even got her pro card. Her name is Kyma and you can find her transformation pictures and testimonial above."]),
 ("Why online vs in person?", ["Here are some things we offer that most in person trainers don’t:",
   "-Work with you to plan out your nutrition for your goal ", "-Provide meal plans that will work for your lifestyle - updated when needed",
   "-Daily chat support, literally we’re one message away ", "-300+ person vegan community accessible just by joining",
   "-Daily group coaching calls1:1 chat with your coach", "-Mindset training and ongoing support ", "-Fully vegan coaches who are in great shape",
   "We don’t see ourselves as “a trainer.” We will help you dial in every aspect of your lifestyle so you can not only get in shape, but be able to maintain it for the rest of your life."]),
 ("I’m very busy, will this still work if I have limited time? ", ["The truth is  everyone is busy. ", "But at the same time, we all have the same 168 hours every single week. ",
   "You. ", "Me. ", "The fit millionaire. ", "The fit multi millionaire.", "The full time mom with 4 kids, who’s in kick ass shape. ", "Don’t get me wrong.",
   "We will 100% personalize your program so that it takes the least possible amount of time every week. ",
   "That being said, the minimum time commitment we ask from a client is 2-3 workout sessions per week, plus a few more hours per week for meal prep."]),
 ("Will this work if I don’t have access to a gym? ", ["Yes, we can build a home training program. The minimum equipment we’ll ask you to get is a set of resistance bands. "]),
 ("Will this require food and calorie tracking? ", ["Yes. Don’t be scared though. 90% of our clients didn’t know how to track when they first started with us. And in a very short period of time became tracking experts.",
   " This will be a new super power you’ll acquire with us because you’ll learn what’s in the food you eat.",
   "And when you’re feeding your body the right nutrients, you become unstoppable in mind, body, and spirit.", "We like to call it “accounting for your body.”"]),
 ("I don’t want to track calories…", ["We understand that under some circumstances it becomes impossible to track your food, and we have ways to work around different scenarios. ",
   "But we expect our clients to track their calorie intake most of the time.", "And on the occasions where you can’t, we provide guidelines to support you. ",
   "If you are dead set against calorie tracking, we’re not a good fit. "]),
 ("I’m afraid I will not follow through, drop off, and waste my money", ["That’s a common fear, but we encourage you to remove this thought from your mind. ", "It is not serving you. ",
   "If you constantly repeat this to yourself, it’ll become a self-fulfilling prophecy.", "You will drop off, and fail no matter what program you do, or who you do it with. ",
   "Replace it with excitement and faith of how kick ass your results will be.", "When you change the way you look at things, the way things look changes."]),
 ("What makes you different from the other coaches?", ["Honestly, we haven’t gone around to check every other coach, and what they offer. ",
   "And I’m sure there are other great coaches out there (we’re not into bad mouthing - that’s bad juju). ",
   "We believe things happen for a reason. It’s not just a “coincidence” that you’re here reading this. The universe brought us together here today. ",
   "And I would encourage you to go with how you feel. ",
   "If you feel that this program might be a good fit for you, then just follow through with the next step and book your consultation. ",
   "But if you feel anything less than that, then we’re probably not right for you. And that’s completely okay!"]),
 ("I travel a lot, can I still do this? ", ["Yes, we’ve had pilots and flight attendants successfully execute the program and get amazing results. As said before, you’ll need to be a little more intentional when planning your meals, and stay in communication with your coach so we can modify your workouts when you have different equipment."]),
 None,  # Waseem quote sits here on the original page
 ("I’m not looking to be a bodybuilder, just improve my fitness a bit, will this work?", ["97% of our clients are not looking to compete or be bodybuilders. Our program can help you with your general fitness, building muscle mass, and getting in better shape without having to compete in bodybuilding. "]),
 ("Do you guys have discounts? ", ["Unfortunately, no. We put a lot of personal effort into our coaching and into our clients. ", "We do have different packages when it comes to length and accountability!"]),
 ("Is this just for people who want to lose weight? ", ["No, we’ve helped many people gain muscle mass. The reason most of our transformations are for fat loss is because most people in the world need help with fat loss. But if you’re one of the rare ones that is looking to gain muscle, we can certainly transform you into a jacked vegan, help you increase strength, and build some quality lean vegan muscle."]),
 ("I’ve spent so much money on other programs, with no results. I’m afraid this will be the same", ["I’m sorry you’ve had bad experiences with other coaching programs. ",
   "But this is similar to dating...", "One bad date doesn't mean you'll never date again.",
   "Your past doesn’t define your present and your future, focus on your vision and on what you want in life. ",
   "I’ve heard similar stories from many of our clients that crushed it with us. ",
   "I’ve been through similar experiences with other coaches myself, and I like to think of those experiences as learning opportunities.",
   "They taught me what not to look for when making a decision about hiring a coach."]),
 ("I’m a complete beginner, will this work for me? ", ["100% a big chunk of our clients are complete beginners who are just starting their fitness journey. "]),
 ("Do I need supplements to participate in your program?", ["Yes, we do recommend some health supplements. And we also recommend protein powder, as it will make it easier for you to consume your daily protein. "]),
 ("I just want to eat whole foods, can you still work with me? ", ["We certainly include a lot of whole foods in your meal plans, but we’ve found that just eating whole foods is not the best approach for good health and fitness. ",
   "Eating only whole foods will make it really hard to hit your protein intake. ", "And protein is key when it comes to building muscle mass, and improving your body composition.",
   "So if you want NOTHING but whole foods, then we're not a good fit."]),
 ("Does this work for raw vegans? ", ["No, we don’t offer raw vegan meal plans. "]),
]
WASEEM = ("Waseem Matthews", "\"I was reluctant at first because I had previously hired an in-person trainer at my gym for about a year after being duped by their sales manager and I wasn't happy at all with how things were progressing. After being in this program for about 5 months, I can't say enough good things about the coaches, community, team and structure of everything. I have been losing between 1-1.5 lbs/week and maintaining muscle mass at the same time. I had been mostly vegan when I began this process and am still mostly vegan. Whether you're 100% vegan, mostly vegan or dabble with it here and there, this program will certainly work for you so long as you put in the effort, hit the gym and just do your best every single day. I can't say enough about how helpful the coaches have been, how enjoyable and friendly the daily coaching calls are and how supporting the entire JV community is!\"")

def faq_html():
    out = []
    for item in FAQ:
        if item is None:
            out.append(f'<figure class="q"><blockquote>{e(WASEEM[1])}</blockquote><figcaption>{e(WASEEM[0])}</figcaption></figure>')
            continue
        q, ps = item
        body = ''.join(f'<p>{e(p.strip())}</p>' for p in ps)
        out.append(f'<details><summary>{e(q.strip())}</summary><div class="a">{body}</div></details>')
    return ''.join(out)

# ---- application (same questions, same GHL custom fields) ----
Q = [
 dict(k='first_name', label='First Name *', ph='First Name', type='text', req=True, ac='given-name'),
 dict(k='last_name', label='Last Name *', ph='Last Name', type='text', req=True, ac='family-name'),
 dict(k='email', label='Email *', ph='Email', type='email', req=True, ac='email'),
 dict(k='phone', label='Phone Number *', ph='Include Country Code Ex. +1### ### ####', type='tel', req=True, ac='tel'),
 dict(k='instagram', label="What's your Instagram handle? (Ex. @julianhierro)", ph='(Ex. @julianhierro)', type='text'),
 dict(k='goals', label='What are your goals?*', req=True, opts=['Weight | Fat-loss', 'Tone-up', 'Improve Health', 'Build my booty', 'All the above']),
 dict(k='habits', label='What bad habits have gotten you to this point?', opts=['Procrastination', 'Emotional eating ', 'Binge eating', 'Laziness ', 'No structure', 'Other']),
 dict(k='why_now', label='Why is now the time to change?', opts=["I'm tired of the image I see in the mirror.", "I'm concerned about my health.", 'My energy levels are non-existent', "I feel lost and don't know how to accomplish my fitness goals", 'All of the above']),
 dict(k='how_soon', label='How soon are you looking to get started?', opts=["NOW I CAN'T WAIT!! (or within 1 week)", "Within 1-2 months (please, comeback when you're ready to start now)"]),
 dict(k='invest', label="We're ONLY looking for people who are serious about making a lifestyle change and investing in their health and fitness.  This is NOT free. Are you willing to invest significantly financially, emotionally, and with time and energy to accomplish your fitness goals?", opts=["Yes, I'm ready to invest financially, emotionally, and with my time and energy change my life.", "No, I'm not ready (STOP filling this form, and come back when you're ready)"]),
 dict(k='reason', label="What's the main reason you want to do this transformation?", ph='(For my health, for my kids, improve self confidence)', type='text'),
 dict(k='attend', label="We take your application very seriously, and we expect you to take your goals very seriously. Please confirm that you'll attend the appointment in a quiet place, ready to take notes and dive in! If you need to reschedule, please do so with at least 24 hours in advance.", opts=["Yes, I understand, and I'll be there on time and ready", "Not sure if I'll make it (please don't book)"]),
]

def form_html():
    out = []
    for q in Q:
        if 'opts' in q:
            boxes = ''.join(f'<label class="opt"><input type="checkbox" name="{q["k"]}" value="{e(o)}"><span>{e(o.strip())}</span></label>' for o in q['opts'])
            out.append(f'<fieldset class="fq{" req" if q.get("req") else ""}" data-k="{q["k"]}"><legend>{e(q["label"])}</legend><div class="opts">{boxes}</div><p class="err"></p></fieldset>')
        else:
            half = ' half' if q['k'] in ('first_name', 'last_name') else ''
            out.append(f'<div class="fq{half}"><label for="f-{q["k"]}">{e(q["label"])}</label>'
                       f'<input id="f-{q["k"]}" name="{q["k"]}" type="{q["type"]}" placeholder="{e(q["ph"])}"'
                       + (f' autocomplete="{q["ac"]}"' if q.get('ac') else '') + (' required' if q.get('req') else '') + '><p class="err"></p></div>')
    return ''.join(out)

g1 = dedupe(M.GRID1, SEEN)
kyma_i = g1.index(M.KYMA) if M.KYMA in g1 else 11
g1a, kyma, g1b = g1[:kyma_i - 2], g1[kyma_i - 2:kyma_i + 1], g1[kyma_i + 1:]
g2 = dedupe(M.GRID2, SEEN)
row3 = dedupe(M.ROW3, SEEN)
team = M.TEAM
g3 = dedupe(M.GRID3, SEEN)
pair = dedupe(M.PAIR, SEEN)

page = open(os.path.join(HERE, 'template.html')).read()
repl = {
 '{{HERO_ID}}': M.HERO_YT,
 '{{GRID1A}}': imgs(g1a), '{{KYMA}}': imgs(kyma), '{{GRID1B}}': imgs(g1b),
 '{{VIDS1}}': vimeo_grid(M.VIDS1), '{{GRID2}}': imgs(g2), '{{VIDS2}}': vimeo_grid(M.VIDS2),
 '{{ROW3}}': imgs(row3, 'rv'),
 '{{TEAM}}': ''.join(f'<figure class="tm"><img src="{local(u)}" alt="{e(n)}" loading="lazy"><figcaption>{e(n)}</figcaption></figure>' for n, u in team),
 '{{GRID3}}': imgs(g3), '{{PAIR}}': imgs(pair), '{{FAQ}}': faq_html(), '{{FAQIMG}}': '',
 '{{FORM}}': form_html(), '{{API}}': API, '{{CAL}}': CAL, '{{PIXEL}}': PIXEL,
 '{{FOOTIMG}}': local(M.FOOT_IMG),
}
for k, v in repl.items(): page = page.replace(k, v)
assert '{{' not in page, page[page.index('{{'):page.index('{{') + 40]
open(os.path.join(HERE, 'index.html'), 'w').write(page)
print('ok', len(page), 'imgs', len(g1) + len(g2) + len(row3) + len(g3) + len(pair))
