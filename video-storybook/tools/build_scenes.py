"""Writes index.html and compositions/*.html for the storybook film.

The output is plain HyperFrames HTML: edit the generated files directly in the
HyperFrames desktop app, or change the data here and run again:
    python3 tools/build_scenes.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMP = ROOT / "compositions"
COMP.mkdir(exist_ok=True)

# Page turns happen at these boundaries (seconds). Scene k runs from B[k] to B[k+1].
B = [7.5, 16.5, 25.5, 34.5, 43.5, 52.5, 61.5, 71.5, 81.5, 90.0, 98.5]
END = 107.0

FONTS = """
    @font-face { font-family: "Fraunces"; src: url("assets/fonts/fraunces.woff2") format("woff2"); font-weight: 100 900; font-style: normal; }
    @font-face { font-family: "Fraunces"; src: url("assets/fonts/fraunces-italic.woff2") format("woff2"); font-weight: 100 900; font-style: italic; }
    @font-face { font-family: "Geist"; src: url("assets/fonts/geist.woff2") format("woff2"); font-weight: 100 900; }"""

# Shared page styles. Book: two 820x900 pages, left page at x 140, spine at x 960, top 90.
PAGE_CSS = """
    #root { position: absolute; inset: 0; overflow: hidden; }
    .lp { position: absolute; left: 140px; top: 90px; width: 820px; height: 900px; }
    .rp { position: absolute; left: 960px; top: 90px; width: 820px; height: 900px; padding: 120px 96px 0 92px; }
    .kick { font: 600 28px/1 "Geist"; letter-spacing: 0.2em; text-transform: uppercase; color: #7a5d22; }
    .ttl { margin-top: 26px; font: italic 400 78px/1.0 "Fraunces"; letter-spacing: -0.02em; color: #1f2a44; }
    .body { margin-top: 40px; font: 400 35px/1.48 "Fraunces"; color: #3a3226; }
    .body .cap { float: left; font: italic 400 124px/0.8 "Fraunces"; color: #8c6a2a; margin: 10px 16px 0 -4px; }
    .detail { margin-top: 34px; padding-top: 20px; border-top: 2px solid rgba(180,138,62,0.45); font: 500 28px/1.4 "Geist"; color: #4d4438; letter-spacing: 0.02em; }
    .folio { position: absolute; bottom: 44px; left: 0; right: 0; text-align: center; font: italic 400 28px/1 "Fraunces"; color: #5e5242; }
    .lfolio { position: absolute; left: 140px; top: 90px; width: 820px; height: 900px; }
    .wash { position: absolute; overflow: hidden; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
    .wash.blob { -webkit-mask-image: url("assets/img/wash-mask.png"); mask-image: url("assets/img/wash-mask.png"); }
    .wash.rect { -webkit-mask-image: url("assets/img/wash-rect.png"); mask-image: url("assets/img/wash-rect.png"); }
    .wash.tall { -webkit-mask-image: url("assets/img/wash-tall.png"); mask-image: url("assets/img/wash-tall.png"); }
    .wash img, .wash video { display: block; width: 100%; height: 100%; object-fit: cover; }
    .splash { position: absolute; display: block; }
    .letter { position: absolute; background: #fffdf8; padding: 10px; box-shadow: 0 14px 30px rgba(40,30,20,0.28), 0 2px 4px rgba(40,30,20,0.2); }
    .letter img { display: block; width: 100%; height: 100%; object-fit: contain; }
    .tape { position: absolute; width: 120px; height: 34px; background: rgba(214,196,150,0.62); }
    .note { position: absolute; font: italic 400 30px/1.25 "Fraunces"; color: #1f2a44; }
    .note b { font: 600 28px/1 "Geist"; letter-spacing: 0.14em; text-transform: uppercase; color: #7a5d22; display: block; margin-bottom: 8px; font-style: normal; }
    .poly { position: absolute; background: #fffdf8; padding: 10px 10px 40px; box-shadow: 0 14px 30px rgba(40,30,20,0.3); }
    .poly video { display: block; width: 100%; height: 100%; object-fit: cover; }"""

# Each scene: id, chapter label, title, body (first letter becomes a drop cap), detail, folio,
# and the left-page art as raw HTML. Art elements carry class "art" so they paint in together.
SCENES = [
    dict(id="once", kick="Chapter One", title="Once upon a time", folio="1",
         body="In Pekalongan, the city of batik, there lived a boy who could not stop asking questions.",
         detail="Miranto Zaenal Arief<br>International Management, Universitas Pekalongan",
         art="""
      <img class="splash art" id="once-sp1" src="assets/img/splash-gold.png" style="left:330px; top:60px; width:520px; height:520px" alt="">
      <img class="splash art" id="once-sp2" src="assets/img/splash-blue.png" style="left:-40px; top:420px; width:460px; height:460px" alt="">
      <div class="wash blob art" id="once-pic" style="left:110px; top:90px; width:600px; height:720px"><img class="paint" src="assets/img/01-portrait-hero.webp" alt="Miranto in a black jacket, arms crossed" style="object-position:50% 30%"></div>"""),
    dict(id="question", kick="Chapter Two", title="The Question", folio="2",
         body="One day he wondered: when AI answers for us, do we still think? He gave the danger a name, the Artificial Illusion of Knowledge (AIK).",
         detail="183 students studied · FEBIC 2026<br>Self-regulated learning to reasoning depth, β 0.573",
         art="""
      <img class="splash art" id="q-sp1" src="assets/img/splash-blue.png" style="left:150px; top:120px; width:600px; height:600px" alt="">
      <img class="splash art" id="q-sp2" src="assets/img/splash-gold.png" style="left:40px; top:40px; width:300px; height:300px" alt="">
      <img class="art" id="q-pic" src="assets/img/portrait-cutout.png" alt="Miranto, cut-out portrait" style="position:absolute; left:340px; top:150px; width:380px; height:auto; -webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 98%); mask-image:linear-gradient(180deg,#000 72%,transparent 98%)">
      <p class="note art" id="q-n1" style="left:70px; top:120px">AI?</p>
      <p class="note art" id="q-n2" style="left:66px; top:610px; width:250px"><b>The evidence</b>183 minds,<br>one question.</p>"""),
    dict(id="stages", kick="Chapter Three", title="Twelve Stages", folio="3",
         body="He carried one message to twelve stages: young people can lead, and they deserve to be heard.",
         detail="Universities, schools, a national library<br>and a state ombudsman",
         art="""
      <img class="splash art" id="st-sp1" src="assets/img/splash-rose.png" style="left:360px; top:420px; width:460px; height:460px" alt="">
      <div class="wash tall art" id="st-pic1" style="left:70px; top:70px; width:330px; height:715px"><img class="paint" src="assets/img/03-stage-screen-genre-diy.webp" alt="Miranto speaking on stage, his face on the big screen"></div>
      <div class="wash rect art" id="st-pic2" style="left:350px; top:250px; width:440px; height:330px"><img class="paint" src="assets/img/03-talkshow-teenage-brain.webp" alt="Youth health talkshow on stage"></div>"""),
    dict(id="ground", kick="Chapter Four", title="The Market Stalls", folio="4",
         body="He learned that theory must survive a market stall. So he walked with batik makers, cracker kitchens and inclusive classrooms.",
         detail="Four MSME programmes<br>Rupiah literacy class, SKB Kota Pekalongan, 2026",
         art="""
      <img class="splash art" id="g-sp1" src="assets/img/splash-sage.png" style="left:-30px; top:300px; width:520px; height:520px" alt="">
      <div class="wash rect art" id="g-pic1" style="left:80px; top:80px; width:620px; height:350px"><img class="paint" src="assets/img/s-cbp-outdoor.webp" alt="Rupiah literacy class with SKB Kota Pekalongan"></div>
      <div class="wash rect art" id="g-pic2" style="left:150px; top:470px; width:600px; height:340px"><img class="paint" src="assets/img/s-batik-pkm.webp" alt="Batik MSME community programme"></div>"""),
    dict(id="steps", kick="Chapter Five", title="Beyond the Sea", folio="5",
         body="His voice crossed borders early. In 2021 he spoke on an international stage, and in 2022 he was chosen as a delegate to Malaysia.",
         detail="Global Millennial MUN, 2021<br>Asia Youth International MUN, Malaysia, 2022",
         art="""
      <img class="splash art" id="sp-sp1" src="assets/img/splash-sage.png" style="left:280px; top:40px; width:540px; height:540px" alt="">
      <img class="splash art" id="sp-sp2" src="assets/img/splash-blue.png" style="left:0px; top:470px; width:420px; height:420px" alt="">
      <div class="letter art" id="sp-l1" style="left:90px; top:110px; width:540px; height:390px"><img src="assets/img/cert-global-millennial-mun-2021.webp" alt="Certificate, Global Millennial MUN 2021"><span class="tape" style="left:200px; top:-16px"></span></div>
      <div class="letter art" id="sp-l2" style="left:220px; top:540px; width:500px; height:270px"><img src="assets/img/proof-ayimun-2022-email.webp" alt="Selection email, AYIMUN Malaysia 2022"><span class="tape" style="left:20px; top:-14px"></span></div>"""),
    dict(id="crown", kick="Chapter Six", title="The First Crown", folio="6",
         body="In Yogyakarta, the city of the Sultan, he won first place as Duta GenRe DIY, and the Sultan himself signed his charter.",
         detail="2023 · Juara 1 Putra, Duta GenRe DIY<br>Governor's charter, Hamengku Buwono X",
         art="""
      <img class="splash art" id="c-sp1" src="assets/img/splash-gold.png" style="left:40px; top:60px; width:600px; height:600px" alt="">
      <div class="wash blob art" id="c-pic" style="left:80px; top:80px; width:560px; height:700px"><img class="paint" src="assets/img/05-genre-diy-2023-tamansari.webp" alt="Duta GenRe DIY 2023 sashes at Tamansari"></div>
      <div class="letter art" id="c-l1" style="left:560px; top:430px; width:220px; height:350px"><img src="assets/img/cert-gubernur-diy-genre-mahasiswa-2023.webp" alt="Governor's charter, 2023"><span class="tape" style="left:50px; top:-16px"></span></div>"""),
    dict(id="sash", kick="Chapter Seven", title="The National Sash", folio="7",
         body="A year later, the whole country was watching. He became Duta GenRe Indonesia 2024.",
         detail="Denpasar, Bali<br>17 to 21 September 2024",
         art="""
      <img class="splash art" id="s-sp1" src="assets/img/splash-gold.png" style="left:-20px; top:-10px; width:820px; height:820px" alt="">
      <div class="wash blob art" id="s-pic1" style="left:70px; top:70px; width:520px; height:660px"><img class="paint" src="assets/img/s-genre-indonesia-2024.webp" alt="Duta GenRe Indonesia 2024 on stage"></div>
      <div class="wash rect art" id="s-pic2" style="left:430px; top:520px; width:360px; height:300px"><img class="paint" src="assets/img/05-genre-indonesia-auditorium-selfie.webp" alt="Auditorium selfie with the national sash"></div>"""),
    dict(id="impact", kick="Chapter Eight", title="What the Sash Was For", folio="8",
         body="The sash was never the ending. It was for the young people, the marginal groups and the small enterprises the programme reached.",
         detail="From The Impact Film, GenRe 2023 to 2024<br>Film: GenRe Indonesia",
         art="""
      <img class="splash art" id="i-sp1" src="assets/img/splash-blue.png" style="left:60px; top:160px; width:700px; height:600px" alt="">
      <div class="wash rect art" id="i-frame" style="left:60px; top:230px; width:700px; height:400px"><video id="i-vid" class="clip" src="assets/video/impact-excerpt.mp4" muted playsinline data-start="0.5" data-duration="9.5" data-track-index="2"></video></div>
      <p class="note art" id="i-n1" style="left:70px; top:670px; font-size:30px">Kena GenRe, Yogyakarta<br><span style="font:500 28px Geist; letter-spacing:.1em; text-transform:uppercase; color:#7a5d22">Film: GenRe Indonesia</span></p>"""),
    dict(id="docs", kick="Chapter Nine", title="Every Day After", folio="9",
         body="And so the work went on, in classrooms, on stages, in the field and on the feed.",
         detail="Documentary clips<br>Nothing here was staged for the film",
         art="""
      <img class="splash art" id="d-sp1" src="assets/img/splash-rose.png" style="left:200px; top:200px; width:520px; height:520px" alt="">
      <div class="poly art" id="d-p1" style="left:60px; top:130px; width:230px; height:449px"><video id="d-v1" class="clip" src="assets/video/doc-02.mp4" muted playsinline data-start="0.5" data-duration="7.5" data-track-index="2"></video></div>
      <div class="poly art" id="d-p2" style="left:300px; top:220px; width:230px; height:449px"><video id="d-v2" class="clip" src="assets/video/doc-05.mp4" muted playsinline data-start="0.5" data-duration="7.5" data-track-index="3"></video></div>
      <div class="poly art" id="d-p3" style="left:540px; top:110px; width:230px; height:449px"><video id="d-v3" class="clip" src="assets/video/doc-09.mp4" muted playsinline data-start="0.5" data-duration="7.5" data-track-index="4"></video></div>"""),
    dict(id="jury", kick="Chapter Ten", title="From Contestant to Judge", folio="10",
         body="In 2026 he sat on the other side of the table, as a judge for Duta Budaya DIY. And the story is still being written.",
         detail="Jury, 7th generation Duta Budaya DIY<br>16 November 2025 to 13 February 2026",
         art="""
      <img class="splash art" id="j-sp1" src="assets/img/splash-sage.png" style="left:260px; top:60px; width:560px; height:560px" alt="">
      <div class="wash blob art" id="j-pic" style="left:110px; top:70px; width:470px; height:590px"><img class="paint" src="assets/img/s-headshot.webp" alt="Portrait of Miranto smiling"></div>
      <div class="letter art" id="j-l1" style="left:360px; top:560px; width:400px; height:300px"><img src="assets/img/cert-juri-duta-budaya-diy-2026.webp" alt="Jury certificate, Duta Budaya DIY"><span class="tape" style="left:140px; top:-16px"></span></div>"""),
]

TILTS = {"sp-l1": -3, "sp-l2": 2.5, "c-l1": 4, "j-l1": -2.5, "d-p1": -3, "d-p2": 2, "d-p3": -1.5}


def scene_html(s, dur):
    sid = s["id"]
    body = s["body"]
    cap, rest = body[0], body[1:]
    rot_css = "".join(f"\n    #{k} {{ rotate: {v}deg; }}" for k, v in TILTS.items() if f'id="{k}"' in s["art"])
    out = dur - 0.55   # content gone just before the next page turns
    wash_line = (f'    tl.to("#{sid}-left .wash", {{ scale: 1.03, duration: {dur - 2.6:.2f}, ease: "none" }}, 1.9);\n' if 'class="wash' in s["art"] else "")
    return f"""<template>
  <style>{FONTS}{PAGE_CSS}{rot_css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080" data-layout-allow-overlap>
    <div class="lp" id="{sid}-left">{s['art']}
      <p class="folio">{int(s['folio']) * 2 - 1 + 2}</p>
    </div>
    <div class="rp" id="{sid}-right">
      <p class="kick">{s['kick']}</p>
      <h2 class="ttl">{s['title']}</h2>
      <p class="body"><span class="cap">{cap}</span>{rest}</p>
      <p class="detail">{s['detail']}</p>
      <p class="folio">{int(s['folio']) * 2 + 2}</p>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    // the illustration paints in after the page lands
    tl.fromTo("#{sid}-left .splash", {{ opacity: 0, scale: 0.82 }}, {{ opacity: 0.9, scale: 1, duration: 1.2, stagger: 0.18, ease: "power2.out" }}, 0.55);
    tl.fromTo("#{sid}-left .art:not(.splash)", {{ opacity: 0, scale: 1.05 }}, {{ opacity: 1, scale: 1, duration: 1.1, stagger: 0.28, ease: "power2.out" }}, 0.8);
{wash_line}    // the words are written in, line by line
    tl.fromTo("#{sid}-right > *", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.7, stagger: 0.32, ease: "power2.out" }}, 1.0);
    // everything lifts off the paper just before the page turns
    tl.to(["#{sid}-left > *", "#{sid}-right > *"], {{ opacity: 0, duration: 0.35, ease: "power1.in" }}, {out - 0.35:.2f});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


# ---------- cover: the closed book opens ----------
COVER = f"""<template>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #book {{ position: absolute; inset: 0; perspective: 2600px; }}
    .pg {{ position: absolute; top: 90px; width: 820px; height: 900px; background-size: 100% 100%; }}
    #title-page {{ left: 960px; background-image: url("assets/img/paper-r.jpg"); box-shadow: 0 30px 60px rgba(0,0,0,0.45); }}
    #title-page .tp {{ position: absolute; left: 0; right: 0; top: 300px; text-align: center; }}
    .tp .k {{ font: 600 28px/1 "Geist"; letter-spacing: 0.3em; text-transform: uppercase; color: #7a5d22; }}
    .tp h2 {{ margin-top: 30px; font: italic 400 64px/1.05 "Fraunces"; color: #1f2a44; }}
    .tp p {{ margin-top: 30px; font: 400 32px/1.4 "Fraunces"; color: #4d4438; }}
    #cover {{ position: absolute; left: 960px; top: 84px; width: 834px; height: 912px; transform-origin: 0% 50%; transform-style: preserve-3d; }}
    .face {{ position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; border-radius: 4px 14px 14px 4px; }}
    #front {{ background: url("assets/img/sky.jpg") 35% 50% / 260% auto; box-shadow: 0 40px 80px rgba(0,0,0,0.55), inset 14px 0 18px rgba(0,0,0,0.35); }}
    #front .frame {{ position: absolute; inset: 40px; border: 2px solid rgba(201,164,92,0.85); }}
    #front .frame::after {{ content: ""; position: absolute; inset: 10px; border: 1px solid rgba(201,164,92,0.5); }}
    #front .ct {{ position: absolute; left: 0; right: 0; top: 230px; text-align: center; color: #f3eee4; }}
    .ct .k {{ font: 600 28px/1 "Geist"; letter-spacing: 0.34em; text-transform: uppercase; color: #c9a45c; }}
    .ct h1 {{ margin-top: 40px; font: italic 400 58px/1 "Fraunces"; color: #e6dccb; }}
    .ct .nm {{ margin-top: 18px; font: 400 116px/0.95 "Fraunces"; letter-spacing: -0.02em; }}
    .ct .nm2 {{ margin-top: 14px; font: italic 400 46px/1 "Fraunces"; color: #c9a45c; }}
    .ct img {{ display: block; width: 120px; margin: 120px auto 0; }}
    #back {{ transform: rotateY(180deg); background: url("assets/img/paper-l.jpg") 0 0 / 100% 100%; }}
    #back img {{ position: absolute; opacity: 0.55; }}
  </style>
  <div id="root" data-composition-id="cover" data-width="1920" data-height="1080" data-layout-allow-overlap>
    <div id="book">
      <div id="shift" style="position:absolute; inset:0">
        <div class="pg" id="title-page">
          <div class="tp"><p class="k">A storybook</p><h2>The Tale of<br>Miranto Zaenal Arief</h2><p>Pekalongan, Central Java</p></div>
        </div>
        <div id="cover">
          <div class="face" id="front">
            <div class="frame"></div>
            <div class="ct" id="cover-copy"><p class="k">Vol. I</p><h1>The Tale of</h1><p class="nm">Miranto</p><p class="nm2">Zaenal Arief</p><img src="assets/img/mza-cream.svg" alt="MZA monogram"></div>
          </div>
          <div class="face" id="back">
            <img src="assets/img/splash-gold.png" style="left:120px; top:90px; width:420px; height:420px" alt="">
            <img src="assets/img/splash-blue.png" style="left:330px; top:420px; width:460px; height:460px" alt="">
            <img src="assets/img/splash-rose.png" style="left:40px; top:520px; width:300px; height:300px" alt="">
          </div>
        </div>
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#shift", {{ x: -410, y: 30, scale: 0.94 }}, {{ x: -410, y: 0, scale: 1, duration: 1.4, ease: "power2.out" }}, 0);
    tl.fromTo("#cover-copy > *", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.8, stagger: 0.3, ease: "power2.out" }}, 0.5);
    // the cover swings open around the spine while the book slides to centre
    tl.to("#cover", {{ rotationY: -180, duration: 1.5, ease: "power2.inOut" }}, 3.7);
    tl.to("#shift", {{ x: 0, duration: 1.5, ease: "power2.inOut" }}, 3.7);
    tl.fromTo("#title-page .tp > *", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.7, stagger: 0.25, ease: "power2.out" }}, 4.75);
    tl.to("#title-page .tp > *", {{ opacity: 0, duration: 0.3, ease: "power1.in" }}, 6.95);
    window.__timelines["cover"] = tl;
  </script>
</template>
"""

# ---------- the page turn: a blank leaf swings from right to left ----------
TURN = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; perspective: 2600px; }}
    #leaf {{ position: absolute; left: 960px; top: 90px; width: 820px; height: 900px; transform-origin: 0% 50%; transform-style: preserve-3d; }}
    .side {{ position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; background-size: 100% 100%; }}
    #lf {{ background-image: url("assets/img/paper-r.jpg"); }}
    #lb {{ background-image: url("assets/img/paper-l.jpg"); transform: rotateY(180deg); }}
    .shade {{ position: absolute; inset: 0; background: linear-gradient(90deg, rgba(30,24,16,0.35), rgba(30,24,16,0) 60%); opacity: 0; }}
  </style>
  <div id="root" data-composition-id="turn" data-width="1920" data-height="1080" data-layout-allow-overlap>
    <div id="leaf"><div class="side" id="lf"><div class="shade" id="sf"></div></div><div class="side" id="lb"><div class="shade" id="sb"></div></div></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#leaf", {{ rotationY: 0 }}, {{ rotationY: -180, duration: 0.95, ease: "power2.inOut" }}, 0.02);
    tl.fromTo("#sf", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.47, ease: "power1.in" }}, 0.02);
    tl.fromTo("#sb", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.47, ease: "power1.out" }}, 0.5);
    window.__timelines["turn"] = tl;
  </script>
</template>
"""

# ---------- the book itself: two blank pages, open on the desk ----------
BOOK = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #board {{ position: absolute; left: 126px; top: 80px; width: 1668px; height: 920px; border-radius: 10px; background: #1b2846; box-shadow: 0 40px 90px rgba(0,0,0,0.55); }}
    .pg {{ position: absolute; top: 90px; width: 820px; height: 900px; background-size: 100% 100%; }}
    #pl {{ left: 140px; background-image: url("assets/img/paper-l.jpg"); }}
    #pr {{ left: 960px; background-image: url("assets/img/paper-r.jpg"); }}
  </style>
  <div id="root" data-composition-id="book" data-width="1920" data-height="1080" data-layout-allow-overlap>
    <div id="board"></div><div class="pg" id="pl"></div><div class="pg" id="pr"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.set("#board", {{ opacity: 1 }}, 0);
    window.__timelines["book"] = tl;
  </script>
</template>
"""

# ---------- the end ----------
ENDS = f"""<template>
  <style>{FONTS}{PAGE_CSS}
    #e-logo {{ position: absolute; left: 160px; top: 300px; width: 500px; }}
    .ttl.big {{ font-size: 140px; margin-top: 40px; }}
  </style>
  <div id="root" data-composition-id="ending" data-width="1920" data-height="1080" data-layout-allow-overlap>
    <div class="lp" id="ending-left">
      <img class="splash art" src="assets/img/splash-gold.png" style="left:90px; top:120px; width:640px; height:640px" alt="">
      <img class="art" id="e-logo" src="assets/img/mza-navy.svg" alt="MZA monogram">
    </div>
    <div class="rp" id="ending-right" style="padding-top:170px">
      <p class="kick">Epilogue</p>
      <h2 class="ttl big">The End</h2>
      <p class="body" style="margin-top:20px; font-style:italic">... for now.</p>
      <p class="detail">Read the full story<br><span style="color:#1f2a44">zaenalariefrl-glitch.github.io/<br>miranto-zaenal-arief</span></p>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#ending-left .splash", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 0.85, scale: 1, duration: 1.3, ease: "power2.out" }}, 0.55);
    tl.fromTo("#e-logo", {{ opacity: 0, scale: 1.06 }}, {{ opacity: 1, scale: 1, duration: 1.2, ease: "power2.out" }}, 0.9);
    tl.fromTo("#ending-right > *", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.8, stagger: 0.4, ease: "power2.out" }}, 1.2);
    tl.to("#ending-right .ttl", {{ scale: 1.02, duration: 5, ease: "none", transformOrigin: "0% 50%" }}, 3.0);
    window.__timelines["ending"] = tl;
  </script>
</template>
"""


def host(cid, src, start, dur, track):
    return (f'      <div id="h-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{src}.html" '
            f'data-start="{start:g}" data-duration="{dur:g}" data-track-index="{track}" data-track-kind="graphics" '
            f'data-width="1920" data-height="1080"></div>')


def main():
    (COMP / "cover.html").write_text(COVER)
    (COMP / "book.html").write_text(BOOK)
    (COMP / "ending.html").write_text(ENDS)
    hosts = [host("cover", "cover", 0, B[0] + 0.5, 3), host("book", "book", B[0], END - B[0], 1)]
    bounds = B + [END]
    for k, s in enumerate(SCENES):
        start, dur = bounds[k], bounds[k + 1] - bounds[k]
        (COMP / f"{s['id']}.html").write_text(scene_html(s, dur))
        hosts.append(host(s["id"], s["id"], start, dur, 2))
    hosts.append(host("ending", "ending", B[-1], END - B[-1], 2))
    turns, sfx = [], []
    for i, b in enumerate(B):
        (COMP / f"turn{i}.html").write_text(TURN.replace('"turn"', f'"turn{i}"'))
        turns.append(host(f"turn{i}", f"turn{i}", b - 0.5, 1.0, 4))
        sfx.append(f'      <audio id="sfx-turn{i}" class="clip" src="assets/sfx/page-turn.mp3" data-start="{b - 0.42:.2f}" data-duration="0.57" data-track-index="{6 + i % 2}" data-volume="0.55"></audio>')
    sfx.append('      <audio id="sfx-open" class="clip" src="assets/sfx/page-turn.mp3" data-start="3.75" data-duration="0.57" data-track-index="8" data-volume="0.6"></audio>')
    sfx.append('      <audio id="sfx-land" class="clip" src="assets/sfx/book-thump.mp3" data-start="5.15" data-duration="1.2" data-track-index="9" data-volume="0.55"></audio>')
    sfx.append(f'      <audio id="sfx-sash" class="clip" src="assets/sfx/chime.mp3" data-start="{B[6] + 1.1:.2f}" data-duration="2.5" data-track-index="8" data-volume="0.35"></audio>')
    sfx.append(f'      <audio id="sfx-end" class="clip" src="assets/sfx/chime.mp3" data-start="{B[-1] + 1.3:.2f}" data-duration="2.5" data-track-index="9" data-volume="0.35"></audio>')
    index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #0b1426; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
      #sky {{ position: absolute; inset: -40px; width: calc(100% + 80px); height: calc(100% + 80px); object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END:g}" data-width="1920" data-height="1080">
      <img id="sky" class="clip" src="assets/img/sky.jpg" alt="" data-start="0" data-duration="{END:g}" data-track-index="0">
{chr(10).join(hosts)}
{chr(10).join(turns)}
{chr(10).join(sfx)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#sky", {{ x: -20, scale: 1.0 }}, {{ x: 20, scale: 1.04, duration: {END:g}, ease: "none" }}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (ROOT / "index.html").write_text(index)
    print("scenes", len(SCENES), "end", END)


main()
