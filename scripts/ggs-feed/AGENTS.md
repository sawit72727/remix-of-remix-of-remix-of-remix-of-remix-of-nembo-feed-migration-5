- Feed 72 uses build_therapists_72.py and embedded portraits for one preview/download PNG; why: faces stay original and remix-safe.
- Feed 73: build_promo_73.py + promo73.json, AI pictures only, one preview/download PNG; why: owner rejected reused photos.
- Feed 74: build_open_74.py + open74.json (reuses build_promo_73 frame helpers); AI model cut out on a plain pink backdrop (owner rejected a photo background) plus botanical title art, one preview/download PNG; why: hours stay tested and preview matches download.
- Feed 75 uses build_home_75.py and home75.json for a single embedded preview/download PNG; keep the scooter cutout within the braid opening and omit star decorations because the owner wants clear headroom.
- Feed 76 uses build_benefits_76.py and benefits76.json for one embedded preview/download PNG; render its title with real font glyphs to preserve spelling and rebuild after composition changes.

- Feed 77 is rebuilt by build_nails_77.py from the embedded 24 fps window clip in nails77-inputs: each shot is motion-interpolated to 60 fps and the hard cut is dissolved, never frame-duplicated; why: the owner found duplicated frames and the cut choppy, and preview/download/remixes must share one MP4 plus poster.
- Feed 78 uses build_contact_78.py and contact78.json (tested against home75/open74 data) with Feed 75's scooter cutout and rasterised brand-icon glyphs in contact78-inputs, one embedded preview/download PNG; why: contact details stay consistent across slides and preview matches download.
- Feed 78 centres on the braid opening's measured optical centre (CX 1082), has no typed brand line on top, and keeps its tagline in the frame's bottom pedestal; why: the owner found the typed "GGS Beauty" header detached and asked for precise alignment
- Feed 79 uses build_promo_79.py with its AI lotion scene in promo79-inputs and real-font price text, one preview/download PNG; why: price spelling stays exact and preview matches download.
