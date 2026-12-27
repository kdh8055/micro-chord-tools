#!/usr/bin/env python3
"""Generate 30 long-tail SEO landing pages + sitemap.xml + robots.txt for Tool #11."""

from datetime import date
import html
import json
from pathlib import Path
from urllib.parse import urlencode

BASE_URL = "https://micro-chord-tools.kdh8055.workers.dev"
SISTER_SHEET_URL = "https://micro-sheet-tools.kdh8055.workers.dev"
GUMROAD_URL = "https://kdhorizon20.gumroad.com/l/ibuisn"

PAGES = [
    # --- Guitar Chords ---
    {
        "slug": "blank-guitar-chord-chart-pdf",
        "cat": "Guitar Chords",
        "h1": "Blank Guitar Chord Chart PDF Generator",
        "title": "Free Blank Guitar Chord Chart PDF & SVG Generator (A4 & US Letter)",
        "desc": "Create and print crisp blank 6-string guitar chord box sheets in A4 or US Letter. Export vector PDF, SVG, or 300dpi JPG, or click frets to add dots.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "16"},
        "bullets": [
            "Balanced 16-box (4x4) vertical grid with heavy nut bar and chord name underlines",
            "Click any fret or above the nut to place dots, root notes, open (O), or mute (X) marks",
            "Instant 100% vector PDF, editable SVG, and 300dpi JPG for A4, US Letter, and A3"
        ],
        "faqs": [
            ("Can I print this blank guitar chord chart on both A4 and US Letter?", "Yes. Select A4 or US Letter in the generator and the vertical spacing automatically justifies from top to bottom margin."),
            ("Can I fill in chord dots before exporting to PDF?", "Yes. Click directly on any fret cell on the preview to toggle finger dots and root highlights before clicking PDF, SVG, or JPG.")
        ]
    },
    {
        "slug": "guitar-chord-boxes-12-per-page",
        "cat": "Guitar Chords",
        "h1": "Large 12-Box Guitar Chord Sheet (3×4 Grid)",
        "title": "Large 12 Guitar Chord Boxes Per Page — Printable PDF & SVG",
        "desc": "Print oversized 12-box (3x4) blank guitar chord sheets ideal for beginners, kids, and classroom teaching. Free vector PDF, SVG, and 300dpi JPG.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "12"},
        "bullets": [
            "Extra-large 3x4 chord grids designed for easy handwritten fingerings and beginner lessons",
            "Dedicated open/mute symbol zone above the nut so markings never collide with chord titles",
            "Supports optional ultra-thin bottom Notes Box for strumming patterns and lesson tips"
        ],
        "faqs": [
            ("Who is the 12-box layout best for?", "Music teachers, young learners, and guitarists who prefer large, easy-to-read chord diagrams on a music stand."),
            ("Does it include space to write chord names?", "Yes. Each box includes a clean top label zone with a subtle guide line.")
        ]
    },
    {
        "slug": "guitar-chord-boxes-20-per-page",
        "cat": "Guitar Chords",
        "h1": "20-Box Guitar Chord Diagram Sheet (4×5 Grid)",
        "title": "20 Blank Guitar Chord Boxes Per Page — Free PDF & SVG Generator",
        "desc": "Generate studio-grade 20-box (4x5) blank guitar chord sheets for songwriting, chord dictionaries, and guitar binders. Free vector PDF & SVG export.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "20"},
        "bullets": [
            "Compact 4x5 layout fits a full song's chord vocabulary cleanly on one page",
            "Start fret selector automatically switches the heavy nut bar to position markers (3fr, 5fr, 7fr)",
            "Save and reload custom chord sheets anytime using JSON presets"
        ],
        "faqs": [
            ("How do I create high-position chord boxes like 5fr or 7fr?", "Change the Start Fret dropdown in the generator; the thick nut line switches to a standard fret wire with a position label."),
            ("Are the exported PDFs crisp when zoomed in on iPad?", "Yes. PDF and SVG exports are pure vector graphics, ideal for GoodNotes, Notability, and forScore.")
        ]
    },
    {
        "slug": "guitar-chord-boxes-30-per-page",
        "cat": "Guitar Chords",
        "h1": "Dense 30-Box Guitar Chord Chart (5×6 Grid)",
        "title": "30 Guitar Chord Boxes Per Page — Compact Reference Sheet PDF",
        "desc": "Maximize page space with a precision 30-box (5x6) blank guitar chord chart template. Free printable vector PDF, SVG, and 300dpi JPG.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "30"},
        "bullets": [
            "High-density 5x6 layout engineered with crisp 0.3–0.45 pt lines that stay legible when printed",
            "Ideal for jazz voicing catalogs, chord-melody studies, and compact gig reference sheets",
            "Works in both Portrait and Landscape orientations across A4, US Letter, and A3"
        ],
        "faqs": [
            ("Will 30 chord boxes stay sharp on a home printer?", "Yes. Print at 100% Actual Size using the vector PDF export for razor-sharp fret grids."),
            ("Can I switch line weight to thinner lines for dense charts?", "Yes. Choose Thin (0.3 pt) in Fine Tuning for an extra-clean dense grid.")
        ]
    },
    {
        "slug": "guitar-open-chords-chart-printable",
        "cat": "Guitar Chords",
        "h1": "Printable Guitar Open Chords Reference Chart",
        "title": "Guitar Open Chords Chart Printable PDF — Essential Beginner Chords",
        "desc": "Download a clean, printable essential guitar open chords chart (C, G, D, A, E, Am, Em, Dm, F, 7ths) with root highlights. Edit any chord and export PDF/SVG.",
        "params": {"quickFill": "guitar_open"},
        "bullets": [
            "Pre-filled with 20 essential open and 7th guitar chords with clear root-note highlights",
            "Fully interactive: click any diagram to adjust fingerings, rename chords, or add notes",
            "Clean Swiss-style monochrome engraving ready for studio walls and student folders"
        ],
        "faqs": [
            ("Can I customize the open chords before downloading?", "Yes. Click any fret dot, open/mute marker, or chord name to modify it before exporting."),
            ("Is there a complete bundle of pre-made reference charts?", "Yes. The 70-Template Pack includes 11 ready-to-print master reference charts for Guitar, Ukulele, Bass, and Piano in SVG, AI, and PDF.")
        ]
    },
    {
        "slug": "guitar-barre-chords-chart-pdf",
        "cat": "Guitar Chords",
        "h1": "Guitar Barre Chords Chart PDF (E-Shape & A-Shape)",
        "title": "Printable Guitar Barre Chords Chart PDF — E & A Shapes (Major, Minor, 7th)",
        "desc": "Generate and print a clean guitar barre chords reference sheet featuring movable E-shape and A-shape major, minor, and dominant 7th voicings.",
        "params": {"quickFill": "guitar_barre"},
        "bullets": [
            "Includes full rounded barre bars, position fret markers (3fr, 5fr, 7fr), and root indicators",
            "Covers movable E, Em, E7, A, Am, and A7 shapes across the neck",
            "Export as crisp vector PDF, Illustrator-ready SVG, or 300dpi JPG"
        ],
        "faqs": [
            ("How are root notes shown on the barre chord chart?", "Root notes are marked with a distinct ringed dot so guitarists can quickly locate movable shapes on the 6th and 5th strings."),
            ("Can I flip the barre chords for left-handed players?", "Yes. Check Left-Handed in Diagram Setup to mirror string order, barre direction, and fret markers.")
        ]
    },
    {
        "slug": "guitar-jazz-7th-chords-chart",
        "cat": "Guitar Chords",
        "h1": "Guitar Jazz 7th & Extended Chords Chart",
        "title": "Printable Guitar Jazz Chords Chart PDF — Maj7, m7, Dom7, m7b5, 9th",
        "desc": "Print a clean guitar jazz chord reference sheet with movable Maj7, m7, Dom7, m7b5, dim7, 9th, and 13th voicings. Editable vector PDF & SVG.",
        "params": {"quickFill": "guitar_jazz"},
        "bullets": [
            "Essential shell and movable jazz voicings pre-plotted with root notes and muted strings",
            "Click any box to add custom extensions, alterations, or ii-V-I progressions",
            "Supports multilingual titles (English, Korean, Japanese, Chinese) in PDF and SVG"
        ],
        "faqs": [
            ("Can I edit these voicings for a specific jazz standard?", "Yes. Click dots to move voicings and click titles to type chord symbols for any tune."),
            ("Can I save my custom jazz chord sheet for later?", "Yes. Use Save Preset (.json) to archive and reload your custom diagrams anytime.")
        ]
    },
    {
        "slug": "left-handed-guitar-chord-chart-pdf",
        "cat": "Left-Handed",
        "h1": "Left-Handed Guitar Chord Chart PDF Generator",
        "title": "Free Left-Handed Guitar Chord Chart PDF & SVG Generator",
        "desc": "Create accurate mirrored left-handed guitar chord sheets with reversed string order (high e to low E) and right-side fret numbers. Free PDF & SVG.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "16", "left": "1"},
        "bullets": [
            "True left-handed mirroring flips all 6 strings, barre bars, and position fret labels",
            "Works seamlessly with Quick Fill chord presets or custom click-to-mark diagrams",
            "Zero distortion when printed on A4 or US Letter at 100% scale"
        ],
        "faqs": [
            ("Does Left-Handed mode also flip pre-filled chords?", "Yes. Switching Left-Handed on automatically mirrors every chord box and fretboard diagram in real time."),
            ("Are left-handed templates included in the paid bundle?", "Yes. Dedicated left-handed chord and 12-fret fretboard files are included in SVG, AI, and PDF.")
        ]
    },
    {
        "slug": "guitar-chord-sheet-with-notes-box",
        "cat": "Guitar Chords",
        "h1": "Guitar Chord Worksheet with Bottom Notes Box",
        "title": "Printable Guitar Chord Sheet with Notes Box — Free Lesson PDF",
        "desc": "Print a clean guitar chord diagram worksheet featuring an ultra-thin bottom Notes Box for strumming patterns, capo notes, and homework.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "16", "notes": "1"},
        "bullets": [
            "Minimalist 0.3 pt border-only Notes Box aligned cleanly to the bottom page margin",
            "Toggle Notes Box for Page 1 only or All Pages across multi-sheet printouts",
            "Language-free clean design ideal for private teachers and songwriting notebooks"
        ],
        "faqs": [
            ("Can I put the Notes Box on every page of a multi-page PDF?", "Yes. Enable Notes Box and check the All p. checkbox right next to it."),
            ("Does the Notes Box overlap with chord boxes?", "No. The layout engine dynamically recalculates vertical spacing so chord boxes stay balanced above the notes area.")
        ]
    },
    # --- Fretboards ---
    {
        "slug": "blank-guitar-fretboard-diagram-12-fret",
        "cat": "Fretboards",
        "h1": "Blank Guitar 12-Fret Fretboard Diagram PDF",
        "title": "Free Blank Guitar Fretboard Diagram (12 Frets) — Printable PDF & SVG",
        "desc": "Print clean horizontal 12-fret guitar fretboard sheets with authentic 3, 5, 7, 9, and double-12 inlay markers. Click to map scales or export blank PDF.",
        "params": {"cat": "fretboard", "preset": "Guitar 12-Fr", "density": "4", "orient": "landscape"},
        "bullets": [
            "Accurate 12-fret neck layout with subtle inlay dots at frets 3, 5, 7, 9, and double dots at 12",
            "Choose 3 to 6 fretboards per page in Landscape or Portrait orientation",
            "Click open strings or any fret to plot scale patterns, arpeggios, and CAGED shapes"
        ],
        "faqs": [
            ("Should I print 12-fret diagrams in Landscape or Portrait?", "Landscape gives wider fret spacing for writing note names; Portrait fits more boards vertically. Both are supported."),
            ("Can I hide fret numbers for fretboard memorization quizzes?", "Yes. Uncheck Labels / Fret Nos. in Diagram Setup to create blank quiz sheets.")
        ]
    },
    {
        "slug": "blank-guitar-fretboard-diagram-15-fret",
        "cat": "Fretboards",
        "h1": "Blank Guitar 15-Fret Scale & Arpeggio Diagram",
        "title": "Printable 15-Fret Guitar Fretboard Diagram PDF & SVG Generator",
        "desc": "Generate wide 15-fret blank guitar neck diagrams for upper-register scales, lead solos, and triad inversions. Free vector PDF, SVG, and JPG.",
        "params": {"cat": "fretboard", "preset": "Guitar 15-Fr", "density": "4", "orient": "landscape"},
        "bullets": [
            "Extended 15-fret range covers octave shifts and lead guitar upper-neck positions",
            "Includes inlay dots at frets 3, 5, 7, 9, double-12, and 15 with clean fret numerals",
            "Heavy vertical nut bar clearly anchors open strings on the left (or right for lefties)"
        ],
        "faqs": [
            ("Can I mark root notes differently from other scale tones?", "Yes. Click once for a solid black dot and click a second time for a ringed root marker."),
            ("What formats can I download?", "You can export 300dpi JPG, pure vector SVG, or multi-page vector PDF.")
        ]
    },
    {
        "slug": "left-handed-guitar-fretboard-diagram",
        "cat": "Left-Handed",
        "h1": "Left-Handed Guitar Fretboard Diagram PDF",
        "title": "Left-Handed Guitar Fretboard Diagram Printable PDF & SVG (12 Frets)",
        "desc": "Free mirrored left-handed 12-fret guitar neck diagrams with right-side nut bar and authentic inlay dots. Perfect for left-handed scale practice.",
        "params": {"cat": "fretboard", "preset": "Guitar 12-Fr", "density": "4", "orient": "landscape", "left": "1"},
        "bullets": [
            "Nut and open-string markers positioned naturally on the right for left-handed guitarists",
            "Fret numbers and inlay dots run accurately from right to left",
            "Interactive click-to-mark dots work cleanly in mirrored orientation"
        ],
        "faqs": [
            ("Is the string order accurate for left-handed guitarists?", "Yes. High E remains on top (standard tab/fretboard view) while the nut and frets mirror right-to-left."),
            ("Can I switch to 15 frets in left-handed mode?", "Yes. Select Guitar 15-Fr under the Fretboard tab while keeping Left-Handed enabled.")
        ]
    },
    {
        "slug": "a-minor-pentatonic-scale-fretboard-pdf",
        "cat": "Fretboards",
        "h1": "A Minor Pentatonic Scale Guitar Fretboard Chart",
        "title": "A Minor Pentatonic Scale Fretboard PDF — Printable 12-Fret Diagram",
        "desc": "Download a clean 12-fret A Minor Pentatonic guitar scale chart with highlighted A root notes across the entire neck. Edit and export PDF/SVG.",
        "params": {"quickFill": "scale_pent", "orient": "landscape"},
        "bullets": [
            "Full 12-fret A Minor Pentatonic map (A–C–D–E–G) with every A root clearly ringed",
            "Additional blank fretboards below let you isolate individual CAGED box positions",
            "Print-ready monochrome vector layout ideal for practice rooms and guitar lessons"
        ],
        "faqs": [
            ("Can I add the 5 individual pentatonic positions on the blank boards below?", "Yes. Click directly on the lower blank fretboards to plot Box 1 through Box 5 before exporting."),
            ("Is a C Major scale map also available?", "Yes. Choose C Major Scale from the Quick Fill menu.")
        ]
    },
    {
        "slug": "c-major-scale-guitar-fretboard-chart",
        "cat": "Fretboards",
        "h1": "C Major Scale Guitar Fretboard Map (12 Frets)",
        "title": "C Major Scale Guitar Fretboard Chart PDF — Printable 12-Fret Neck",
        "desc": "Printable 12-fret C Major diatonic scale guitar fretboard diagram with C root notes highlighted. Ideal for memorizing natural notes on the neck.",
        "params": {"quickFill": "scale_cmaj", "orient": "landscape"},
        "bullets": [
            "Maps all natural notes (C–D–E–F–G–A–B) across all 6 strings from open position to fret 12",
            "Ringed root markers make octave shapes immediately visible across the fretboard",
            "Customizable titles, line colors, and margins with instant vector PDF export"
        ],
        "faqs": [
            ("Why is C Major useful for memorizing the fretboard?", "C Major contains all natural notes with no sharps or flats, making it the standard foundation for neck memorization."),
            ("Can I print this on A3 paper as a wall poster?", "Yes. Switch Paper to A3 and Landscape to export a crisp studio wall chart.")
        ]
    },
    # --- Ukulele ---
    {
        "slug": "blank-ukulele-chord-chart-pdf",
        "cat": "Ukulele",
        "h1": "Blank Ukulele Chord Chart PDF Generator (4-String)",
        "title": "Free Blank Ukulele Chord Chart PDF & SVG — 4-String Diagrams",
        "desc": "Create and print crisp 4-string blank ukulele chord box sheets (12, 16, 20, or 30 boxes per page). Click to place fingerings or export blank PDF.",
        "params": {"cat": "chords", "preset": "Ukulele 4-Str", "density": "16"},
        "bullets": [
            "True 4-string ukulele chord grids (G-C-E-A) with thick top nut bar and balanced spacing",
            "Supports 12 to 30 chord boxes per page on A4, US Letter, and A3 paper",
            "Click frets to build custom song chord sheets and export vector PDF, SVG, or 300dpi JPG"
        ],
        "faqs": [
            ("Does this work for Soprano, Concert, and Tenor ukuleles?", "Yes. All three use the standard 4-string grid layout."),
            ("Can I add a Notes Box for ukulele strumming patterns?", "Yes. Check Notes Box under Page & Layout to add a clean minimalist notes area at the bottom.")
        ]
    },
    {
        "slug": "ukulele-basic-chords-chart-printable",
        "cat": "Ukulele",
        "h1": "Printable Essential Ukulele Chords Chart (GCEA)",
        "title": "Ukulele Chords Chart Printable PDF — 16 Essential Beginner Chords",
        "desc": "Print a clean 16-chord ukulele reference sheet (C, G, F, Am, Dm, Em, D, A, 7ths, Bb) in standard GCEA tuning. Customize and export PDF or SVG.",
        "params": {"quickFill": "uke_basic"},
        "bullets": [
            "Pre-loaded with 16 must-know ukulele chords including C, G, F, Am, and movable barre shapes",
            "Root notes highlighted cleanly with open-string indicators above the nut",
            "Editable titles and chords—swap any diagram in seconds for your specific song"
        ],
        "faqs": [
            ("What tuning is the ukulele reference chart in?", "Standard C6 tuning (G-C-E-A), used on Soprano, Concert, and Tenor ukuleles."),
            ("Can I make a left-handed ukulele chord chart from this?", "Yes. Check Left-Handed in Diagram Setup to mirror all 16 ukulele chords immediately.")
        ]
    },
    {
        "slug": "blank-ukulele-fretboard-diagram-12-fret",
        "cat": "Ukulele",
        "h1": "Blank 4-String Ukulele Fretboard Diagram (12 Frets)",
        "title": "Printable Blank Ukulele Fretboard Diagram PDF — 4-String 12 Frets",
        "desc": "Generate clean 4-string ukulele fretboard sheets (12 frets) for mapping scales, melody fingerings, and movable chord inversions. Free PDF & SVG.",
        "params": {"cat": "fretboard", "preset": "Ukulele 12-Fr", "density": "5", "orient": "landscape"},
        "bullets": [
            "4-string horizontal ukulele neck with 12 frets and accurate 3·5·7·9·12 inlay markers",
            "Fit 3 to 6 blank fretboards per page with automatic top-to-bottom vertical balance",
            "Click frets to plot ukulele scales and fingerstyle arrangements"
        ],
        "faqs": [
            ("Can I use this for Baritone ukulele as well?", "Yes. Baritone ukulele also has 4 strings and 12+ frets, so the blank diagram works identically."),
            ("Are fret numbers printed cleanly underneath?", "Yes, frets 3, 5, 7, 9, and 12 are labeled automatically (and can be toggled off for quizzes).")
        ]
    },
    {
        "slug": "left-handed-ukulele-chord-sheet",
        "cat": "Left-Handed",
        "h1": "Left-Handed Ukulele Chord Sheet PDF Generator",
        "title": "Free Left-Handed Ukulele Chord Chart PDF & SVG Template",
        "desc": "Print accurate left-handed 4-string ukulele chord sheets with mirrored string order and barre positions. Export vector PDF, SVG, or 300dpi JPG.",
        "params": {"cat": "chords", "preset": "Ukulele 4-Str", "density": "16", "left": "1"},
        "bullets": [
            "Mirrors 4-string ukulele diagrams cleanly for left-handed players and teachers",
            "Compatible with blank worksheets and pre-filled ukulele chord charts",
            "Pure vector PDF ensures zero blur on home printers and iPad PDF apps"
        ],
        "faqs": [
            ("Can I toggle back to right-handed anytime?", "Yes. Uncheck Left-Handed to switch instantly without losing your plotted dots."),
            ("Does it support 2-Up booklet printing?", "Yes. Check 2-Up Half-Fold to create a compact pocket ukulele chord booklet.")
        ]
    },
    # --- Bass ---
    {
        "slug": "blank-bass-chord-diagram-4-string",
        "cat": "Bass",
        "h1": "Blank 4-String Bass Chord & Arpeggio Box Sheet",
        "title": "Blank 4-String Bass Diagram PDF — Vertical Fret Boxes Generator",
        "desc": "Create printable 4-string bass vertical fret boxes for mapping bass chords, double-stops, and 4-fret arpeggio shapes. Free vector PDF & SVG.",
        "params": {"cat": "chords", "preset": "Bass 4-Str", "density": "16"},
        "bullets": [
            "Crisp 4-string vertical fret grids tailored for bass arpeggios, triads, and chordal bass",
            "Adjustable start fret (1fr to 12fr) automatically updates position markers",
            "Available in 12, 16, 20, 25, or 30 boxes per page"
        ],
        "faqs": [
            ("Does this tool also support 5-string bass?", "Yes. Select Bass 5-Str under the Chords or Fretboard tab for 5-string (B-E-A-D-G) layouts."),
            ("Can I mark root notes on bass arpeggios?", "Yes. Click a fret twice to highlight the root note with a ringed circle.")
        ]
    },
    {
        "slug": "blank-bass-fretboard-diagram-4-string",
        "cat": "Bass",
        "h1": "Blank 4-String Bass Fretboard Diagram (12 Frets)",
        "title": "Printable Blank 4-String Bass Fretboard Diagram PDF & SVG",
        "desc": "Download crisp horizontal 4-string bass guitar fretboard sheets (12 frets) for scale patterns, bassline mapping, and note memorization.",
        "params": {"cat": "fretboard", "preset": "Bass 4-Str", "density": "5", "orient": "landscape"},
        "bullets": [
            "4-string horizontal bass neck (E-A-D-G) with 12 frets and authentic inlay dots",
            "Clean vertical spacing fits 3 to 6 bass fretboards comfortably on one sheet",
            "Click any string and fret to highlight walking-bass patterns and root-fifth shapes"
        ],
        "faqs": [
            ("Can I create a left-handed bass fretboard sheet?", "Yes. Enable Left-Handed in Diagram Setup to mirror the nut and frets."),
            ("Is a bass notes reference map included in the paid bundle?", "Yes. The 70-Template Pack includes a complete 4-string 12-fret Bass Notes Map in SVG, AI, and PDF.")
        ]
    },
    {
        "slug": "blank-5-string-bass-fretboard-pdf",
        "cat": "Bass",
        "h1": "Blank 5-String Bass Fretboard Diagram PDF (12 Frets)",
        "title": "Printable 5-String Bass Fretboard Diagram PDF & SVG (B-E-A-D-G)",
        "desc": "Generate precision 5-string bass fretboard diagrams (12 frets) for extended-range bassists. Print blank or click to mark scales in PDF & SVG.",
        "params": {"cat": "fretboard", "preset": "Bass 5-Str", "density": "4", "orient": "landscape"},
        "bullets": [
            "Dedicated 5-string layout (Low B to G) rarely found in standard blank templates",
            "Authentic fret inlays at 3, 5, 7, 9, and double-12 with crisp vector line weights",
            "Supports A4, US Letter, and A3 paper sizes with instant vector PDF export"
        ],
        "faqs": [
            ("Can I also make 5-string vertical chord boxes?", "Yes. Switch to the Chords tab and select Bass 5-Str."),
            ("Can I print multiple sheets in a single PDF?", "Yes. Increase Sheets up to 20 to export one combined multi-page PDF.")
        ]
    },
    # --- Piano Keyboards ---
    {
        "slug": "blank-piano-keyboard-diagram-pdf",
        "cat": "Piano Keyboards",
        "h1": "Blank Piano Keyboard Diagram PDF Generator",
        "title": "Free Blank Piano Keyboard Diagram PDF & SVG — Printable Worksheets",
        "desc": "Generate and print accurate blank piano keyboard diagrams (1, 2, or 3 octaves) with true asymmetrical black-key offsets. Click keys to mark chords.",
        "params": {"cat": "piano", "preset": "2-Octave", "density": "6"},
        "bullets": [
            "Engineered with authentic asymmetrical 2-and-3 black-key spacing (never distorted evenly)",
            "Choose 1-Octave (C–B), 2-Octave (24 keys), or 3-Octave (36 keys) per diagram",
            "Click any white or black key to place chord/scale dots before exporting PDF or SVG"
        ],
        "faqs": [
            ("Are the black keys proportioned like a real piano?", "Yes. Each octave uses real optical black-key offsets rather than crude equal-width boxes."),
            ("Can I print piano keyboard worksheets for theory exams?", "Yes. Leave diagrams blank and toggle Show Labels off or on depending on whether students write chord names.")
        ]
    },
    {
        "slug": "blank-piano-keyboard-1-octave-worksheet",
        "cat": "Piano Keyboards",
        "h1": "Blank 1-Octave Piano Keyboard Worksheet (C–B)",
        "title": "Printable 1-Octave Blank Piano Keyboard Sheet PDF — Beginner Theory",
        "desc": "Print 2-column 1-octave (C to B) blank piano keyboard sheets for teaching note names, intervals, and basic triads. Free vector PDF & SVG.",
        "params": {"cat": "piano", "preset": "1-Octave", "density": "8"},
        "bullets": [
            "Two-column layout fits 4 to 10 large 1-octave keyboards cleanly on a single page",
            "Wide white keys give students plenty of space to write note letters (C–D–E–F–G–A–B)",
            "Ideal for elementary piano teachers, music theory quizzes, and flashcard prep"
        ],
        "faqs": [
            ("How many 1-octave keyboards fit on one page?", "You can choose 4, 6, 8, or 10 keyboards per page using the Density selector."),
            ("Can I highlight specific notes on black keys?", "Yes. Clicking a black key places a high-contrast white dot (or ringed root marker).")
        ]
    },
    {
        "slug": "blank-piano-keyboard-3-octave-printable",
        "cat": "Piano Keyboards",
        "h1": "Blank 3-Octave Piano Keyboard Diagram (36 Keys)",
        "title": "Printable 3-Octave Piano Keyboard Diagram PDF — Voicings & Scales",
        "desc": "Create wide 3-octave (36-key) blank piano keyboard sheets for two-hand jazz voicings, inversions, and multi-octave scales. Free PDF & SVG.",
        "params": {"cat": "piano", "preset": "3-Octave", "density": "6"},
        "bullets": [
            "Full 36-key span accommodates left-hand bass roots plus right-hand extended voicings",
            "Crisp vector outlines stay legible even in Landscape or multi-diagram sheets",
            "Interactive click-to-mark keys let you build custom piano voicing handouts in seconds"
        ],
        "faqs": [
            ("Is Landscape recommended for 3-octave keyboards?", "Both Portrait and Landscape work cleanly; switch Orient to Landscape for wider individual keys."),
            ("Can I export as an editable SVG for Illustrator or Canva?", "Yes. Click SVG to download a clean, un-rasterized vector file.")
        ]
    },
    {
        "slug": "piano-major-chords-chart-printable",
        "cat": "Piano Keyboards",
        "h1": "Printable Piano Major Chords Chart (2-Octave Keys)",
        "title": "Piano Major Chords Chart Printable PDF — Visual Keyboard Reference",
        "desc": "Download a crisp visual chart of Piano Major Triads on 2-octave keyboards with highlighted root notes. Customize any chord and export PDF or SVG.",
        "params": {"quickFill": "piano_major"},
        "bullets": [
            "Clear 2-octave keyboard diagrams showing exact root, major 3rd, and perfect 5th keys",
            "Root notes are marked with ringed indicators so chord inversions stand out immediately",
            "Want all 12 Major, 12 Minor, 12 Dom7, and 12 Maj7 charts? Get the full 70-Template Pack"
        ],
        "faqs": [
            ("Can I edit a chord into a 7th or 9th chord?", "Yes. Just click any additional key on the keyboard preview to add extensions before downloading."),
            ("Can I change the title to Korean, Japanese, or another language?", "Yes. Non-Latin titles automatically embed clean Noto subset fonts in both PDF and SVG.")
        ]
    },
    {
        "slug": "piano-minor-chords-chart-printable",
        "cat": "Piano Keyboards",
        "h1": "Printable Piano Minor Chords Chart (2-Octave Keys)",
        "title": "Piano Minor Chords Chart Printable PDF — Keyboard Diagrams",
        "desc": "Print a clean visual piano minor chords reference sheet on accurately proportioned 2-octave keyboards. Click to customize and export PDF/SVG.",
        "params": {"quickFill": "piano_minor"},
        "bullets": [
            "Pre-filled minor triad voicings on crisp 2-octave keyboards with root emphasis",
            "Instant click-to-edit keys and chord labels for tailored student handouts",
            "Balanced A4 and US Letter vector PDFs ready for binders or studio walls"
        ],
        "faqs": [
            ("How do I clear all pre-filled dots to start blank?", "Click the Clear Marks button inside Diagram Setup."),
            ("Can I print this in dark indigo or slate gray instead of black?", "Yes. Pick any custom ink color or preset swatch in Fine Tuning.")
        ]
    },
    {
        "slug": "piano-keyboard-worksheet-with-notes-box",
        "cat": "Piano Keyboards",
        "h1": "Piano Keyboard Worksheet with Bottom Notes Box",
        "title": "Printable Piano Keyboard Worksheet with Notes Box — Free Lesson PDF",
        "desc": "Print blank 2-octave piano keyboard worksheets paired with a minimalist ultra-thin bottom Notes Box for fingering notes and theory homework.",
        "params": {"cat": "piano", "preset": "2-Octave", "density": "4", "notes": "1"},
        "bullets": [
            "Combines 4 spacious 2-octave keyboards with a clean 0.3 pt border-only Notes Box",
            "Apply the Notes Box to Page 1 only or All Pages across multi-page lesson packets",
            "Zero visual clutter—designed for clean pen or Apple Pencil handwriting"
        ],
        "faqs": [
            ("Is this compatible with GoodNotes and Notability on iPad?", "Yes. Export as PDF and import directly for sharp vector zoom and handwriting."),
            ("Can I adjust margins for 3-hole binder punching?", "Yes. Increase the L/R margin slider in Fine Tuning up to 28 mm.")
        ]
    },
    # --- Combo & 2-Up Booklets ---
    {
        "slug": "guitar-chords-and-lyrics-sheet-pdf",
        "cat": "Songwriting & Booklets",
        "h1": "Guitar Chords & Lyrics Songwriting Sheet PDF",
        "title": "Printable Guitar Chords & Lyrics Template PDF — Songwriting Paper",
        "desc": "Generate clean songwriting sheets combining 4-box guitar chord strips with dashed lyric lines underneath. Free printable PDF, SVG, and 300dpi JPG.",
        "params": {"cat": "combo", "preset": "Chords+Lyrics", "density": "4"},
        "bullets": [
            "Pairs 4 interactive guitar chord boxes per row with subtle dashed lyric writing lines",
            "Click chord boxes to pre-fill your song's progression before printing",
            "Adjust between 3, 4, or 5 songwriting rows per page with balanced spacing"
        ],
        "faqs": [
            ("Can I also get traditional 5-line sheet music with lyrics?", "Yes. Visit our companion Blank Sheet Music & TAB Generator linked at the bottom of the sidebar."),
            ("Does this work for ukulele songwriting too?", "You can use Chords+Lyrics for 6-string guitar or switch to Ukulele 4-Str with a Notes Box.")
        ]
    },
    {
        "slug": "guitar-chords-and-tab-template-pdf",
        "cat": "Songwriting & Booklets",
        "h1": "Guitar Chord Boxes + 4-Bar TAB Combo Sheet PDF",
        "title": "Printable Guitar Chords and TAB Template PDF & SVG Generator",
        "desc": "Print combined guitar chord diagrams and 6-string 4-bar TAB staves on one page. Ideal for fingerstyle arrangements, riffs, and guitar lessons.",
        "params": {"cat": "combo", "preset": "Chords+TAB", "density": "4"},
        "bullets": [
            "Every row aligns 4 clickable chord boxes directly above a crisp 4-measure 6-string TAB staff",
            "Square line caps on vertical barlines ensure clean corners at any print resolution",
            "Export single sheets or multi-page songbooks in one vector PDF"
        ],
        "faqs": [
            ("Can I add chord dots above the TAB before printing?", "Yes. Click the chord boxes directly on the preview and rename each chord title before exporting."),
            ("Need full-page Guitar or Bass TAB without chord boxes?", "Use our sister Blank Sheet Music & TAB Generator for full-page 6-string and 4-string TAB.")
        ]
    },
    {
        "slug": "2-up-half-fold-guitar-chord-booklet",
        "cat": "Songwriting & Booklets",
        "h1": "2-Up Half-Fold Pocket Guitar Chord Booklet PDF",
        "title": "Printable 2-Up Half-Fold Guitar Chord Booklet PDF — A5 & Half-Letter",
        "desc": "Print two proportionally scaled guitar chord pages side-by-side on one Landscape A4 or US Letter sheet with a dashed center fold guide.",
        "params": {"cat": "chords", "preset": "Guitar 6-Str", "density": "12", "twoUp": "1"},
        "bullets": [
            "Proportionally scales full Portrait master pages to crisp A5 (from A4) or Half-Letter booklets",
            "Includes adjustable Center Gutter (0–24 mm) and dashed Center Fold Line",
            "Automatically numbers left and right booklet pages cleanly at outer bottom corners"
        ],
        "faqs": [
            ("How do I print a 2-Up Half-Fold booklet?", "Export the PDF, print in Landscape at 100% Actual Size, and fold neatly along the center dashed line."),
            ("Can I make a 2-Up booklet for Ukulele or Piano keys too?", "Yes. Keep 2-Up Half-Fold checked and switch tabs to Ukulele or Piano anytime.")
        ]
    }
]


def render_page(page: dict, all_pages: list) -> str:
    slug = page["slug"]
    canonical = f"{BASE_URL}/{slug}/"
    query = urlencode(page["params"])
    launch_url = f"/?{query}"

    related = [p for p in all_pages if p["slug"] != slug and p["cat"] == page["cat"]][:4]
    if len(related) < 4:
        others = [p for p in all_pages if p["slug"] != slug and p not in related]
        related.extend(others[: 4 - len(related)])

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            }
            for q, a in page["faqs"]
        ]
    }

    app_ld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": page["h1"],
        "applicationCategory": "MusicApplication",
        "operatingSystem": "Web",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "url": canonical,
        "description": page["desc"]
    }

    bullets_html = "\n".join(f"        <li>{html.escape(b)}</li>" for b in page["bullets"])
    faqs_html = "\n".join(
        f"""        <div class="faq-item">
          <h3>{html.escape(q)}</h3>
          <p>{html.escape(a)}</p>
        </div>"""
        for q, a in page["faqs"]
    )
    related_html = "\n".join(
        f'        <a class="rel-card" href="/{p["slug"]}/"><span class="rel-cat">{html.escape(p["cat"])}</span><strong>{html.escape(p["h1"])}</strong></a>'
        for p in related
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(page["title"])}</title>
  <meta name="description" content="{html.escape(page["desc"])}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(page["title"])}" />
  <meta property="og:description" content="{html.escape(page["desc"])}" />
  <meta property="og:url" content="{canonical}" />
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <style>
    :root {{
      --bg: #0c0e17;
      --panel: #131726;
      --panel-2: #1a2033;
      --line: #2b3452;
      --text: #eef2ff;
      --muted: #9aa7cc;
      --accent: #10b981;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
      line-height: 1.6;
    }}
    .wrap {{ max-width: 920px; margin: 0 auto; padding: 36px 20px 64px; }}
    .crumb {{ font-size: 13px; color: var(--muted); margin-bottom: 18px; }}
    .crumb a {{ color: #6ee7b7; text-decoration: none; }}
    .hero {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 28px 26px;
      margin-bottom: 24px;
    }}
    .pill {{
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #a7f3d0;
      background: rgba(16, 185, 129, 0.16);
      border: 1px solid rgba(16, 185, 129, 0.45);
      border-radius: 999px;
      padding: 3px 10px;
      margin-bottom: 12px;
    }}
    h1 {{ margin: 0 0 10px; font-size: 28px; line-height: 1.25; letter-spacing: -0.02em; }}
    .lead {{ margin: 0 0 22px; color: var(--muted); font-size: 15.5px; }}
    .cta-row {{ display: flex; flex-wrap: wrap; gap: 10px; }}
    .btn-primary {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: linear-gradient(135deg, #059669, #10b981);
      color: #04201c;
      font-weight: 800;
      font-size: 15px;
      padding: 12px 20px;
      border-radius: 9px;
      text-decoration: none;
      border: 1px solid #34d399;
    }}
    .btn-secondary {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--panel-2);
      color: #a7f3d0;
      font-weight: 700;
      font-size: 14px;
      padding: 12px 18px;
      border-radius: 9px;
      text-decoration: none;
      border: 1px solid var(--line);
    }}
    .section {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 22px 24px;
      margin-bottom: 20px;
    }}
    h2 {{ margin: 0 0 12px; font-size: 18px; color: #d1fae5; }}
    ul {{ margin: 0; padding-left: 20px; color: #cbd5e1; }}
    li {{ margin-bottom: 8px; }}
    .faq-item {{ border-top: 1px solid var(--line); padding: 12px 0; }}
    .faq-item:first-of-type {{ border-top: 0; padding-top: 0; }}
    .faq-item h3 {{ margin: 0 0 4px; font-size: 15px; color: #fff; }}
    .faq-item p {{ margin: 0; font-size: 14px; color: var(--muted); }}
    .rel-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; }}
    .rel-card {{
      display: flex;
      flex-direction: column;
      gap: 4px;
      padding: 12px 14px;
      background: var(--panel-2);
      border: 1px solid var(--line);
      border-radius: 9px;
      text-decoration: none;
      color: var(--text);
    }}
    .rel-card:hover {{ border-color: var(--accent); }}
    .rel-cat {{ font-size: 10.5px; color: #6ee7b7; font-weight: 700; text-transform: uppercase; }}
    .rel-card strong {{ font-size: 13.5px; line-height: 1.35; }}
    .footer {{ margin-top: 28px; font-size: 13px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 16px; justify-content: space-between; }}
    .footer a {{ color: #93c5fd; text-decoration: none; }}
  </style>
</head>
<body>
  <main class="wrap">
    <nav class="crumb">
      <a href="/">Chord &amp; Fretboard Generator</a> &rsaquo; {html.escape(page["cat"])}
    </nav>

    <section class="hero">
      <span class="pill">{html.escape(page["cat"])} · Free SVG / PDF / 300dpi JPG</span>
      <h1>{html.escape(page["h1"])}</h1>
      <p class="lead">{html.escape(page["desc"])}</p>
      <div class="cta-row">
        <a class="btn-primary" href="{launch_url}">Open Pre-Configured Generator &rarr;</a>
        <a class="btn-secondary" href="{GUMROAD_URL}" target="_blank" rel="noopener">70-Template SVG · AI · PDF Pack ($5.99) &rarr;</a>
      </div>
    </section>

    <section class="section">
      <h2>Key Engraving &amp; Print Features</h2>
      <ul>
{bullets_html}
      </ul>
    </section>

    <section class="section">
      <h2>Frequently Asked Questions</h2>
{faqs_html}
    </section>

    <section class="section">
      <h2>Related Printable Diagram Templates</h2>
      <div class="rel-grid">
{related_html}
      </div>
    </section>

    <footer class="footer">
      <span>Engineered for A4, US Letter &amp; A3 · Print at 100% Actual Size</span>
      <span>Need blank staves or TAB? <a href="{SISTER_SHEET_URL}" target="_blank" rel="noopener">Blank Sheet Music &amp; TAB Generator &rarr;</a></span>
    </footer>
  </main>
</body>
</html>
"""


def main() -> None:
    root = Path(__file__).resolve().parent
    today = date.today().isoformat()

    urls = [
        f"""  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>"""
    ]

    for page in PAGES:
        out_dir = root / page["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_page(page, PAGES), encoding="utf-8")
        urls.append(
            f"""  <url>
    <loc>{BASE_URL}/{page["slug"]}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>"""
        )

    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (root / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    (root / "robots.txt").write_text(robots, encoding="utf-8")

    print(f"Generated {len(PAGES)} SEO landing pages + updated sitemap.xml & robots.txt")


if __name__ == "__main__":
    main()
