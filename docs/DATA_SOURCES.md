# Data Sources

## Primary source

**CUNY Student Organizations Directory**  
https://www.cuny.edu/about/administration/offices/student-affairs/programs-services/student-life/student-organizations-directory/  
Directory data endpoint: `https://www.cuny.edu/wp-content/uploads/sites/4/cuny-dtables/b0bb123a565de45276c0494eb233edea.json`  
Retrieved: December 4, 2026.

The directory lists student organizations across CUNY colleges. This project uses the directory to select six representative demo clubs for each of the 19 undergraduate colleges:

- 11 senior colleges
- 7 community colleges
- Macaulay Honors College

Graduate and professional schools in the directory are excluded from the campus picker because the product scope is undergraduate clubs.

## Seed dataset

`app/seed_data/cuny_clubs.py` contains the selected names. Duplicate directory rows and obvious typos are normalized for display. Descriptions, meeting schedules, locations, categories, emojis, and artwork are generated demo data because the directory does not provide those fields.

### BMCC requirement

The BMCC demo includes the requested clubs:

- Business and Entrepreneurship Club — directory source name: “Business & Entrepreneur Club”
- Economics, Equality and Environment Academic Club
- Anime Club
- Computer Programming Club — directory source spelling normalized for display
- Photography Club
- FinTech and Innovation Society

### Display-name normalization

- CCNY's directory entry "ACM Association for Computing Machinery" and Medgar Evers College's "Association for Computer Machinery (ACM)" are both displayed as "Association for Computing Machinery (ACM)".
- BMCC's computer club is displayed as "Computer Programming Club" from a misspelled directory source.
- Guttman's media club is displayed as "Guttman Media Club" from a misspelled directory source.
- The BMCC business club is displayed as the requested "Business and Entrepreneurship Club"; the directory source is "Business & Entrepreneur Club".

### Six demo clubs per college

| CUNY college | Selected demo clubs |
|---|---|
| BMCC | Business and Entrepreneurship Club; Economics, Equality and Environment Academic Club; Anime Club; Computer Programming Club; Photography Club; FinTech and Innovation Society |
| Baruch College | Accounting Society; Actuarial Society; Alternative Investment Club; American Marketing Association; Archery Club; Association for Information Systems |
| Bronx Community College | African Student Association; BCC Student Government Association; Hip Hop Club; Muslim Student Association; Phi Theta Kappa; Spoken Word Club |
| Brooklyn College | Accounting Society; American Sign Language Club; American Medical Students Association; Anime and Manga Corps; Anthropology Club; Badminton Club |
| The City College of New York | Association for Computing Machinery (ACM); American Institute of Architecture Students; American Institute of Chemical Engineers; American Society of Civil Engineers CCNY Student Chapter; Arab Student Association of CCNY; Association for Ethnic Minority Issues |
| New York City College of Technology | American Society of Civil Engineers; American Society of Mechanical Engineers; Bangladesh Student Association; City Tech Pride Club; Data Science and Technology Innovation Club; Economics Club |
| College of Staten Island | African International Club; ALPFA CSI; Asian American Pacific Islander Club; Black Student Union; Japanese Visual Cultural Club; League of Historians |
| Guttman Community College | Abilities Club; Gaming Grizzlies; Guttman Media Club; Muslim Student Association; Phi Theta Kappa Honor Society; Stonewall LGBTQ+ Club |
| Hostos Community College | Animation Club; Caiman Swim Club; English Club; Hostos Environmental Club; The Rainbow Club; The Scholarship Club at Hostos |
| Hunter College | Accounting Society; Asian Student Union; Association of Business Students; Black Student Union; Dance Now; Girls Who Code |
| John Jay College of Criminal Justice | African Student Association; Artist United; Computer Science Society; Criminology Club; Forensic Science Society; International Criminal Justice |
| Kingsborough Community College | Art Club; Art History Club; International Student Union; Kingsborough Theater Club; Photo Club; Recreation Club |
| LaGuardia Community College | Entrepreneur Club; Film Club; International Students Club; Nutrition & Culinary Management Club; STEM Club; Theatre Club |
| Lehman College | African Students Association; Afrobeats Dance Club; Anime & Storytelling Club; Dance Ensemble; Film & Theatre Club; Hana Maru Club |
| Macaulay Honors College | Book Club; Chamber Music Society; Chess Club; Comedy Collective; D&D Guild; Macaulay Business Club |
| Medgar Evers College | Association for Computing Machinery (ACM); Caribbean Village; Creative Soul Art Club; Entrepreneurship & Technology Club; Haitian American Student Association; MEC Allstars Dance Team |
| Queens College | Anime Club; Arabian Club; Ascend Queens College Chapter; Business and Liberal Arts Student Association; Caribbean Student Association; Ceramics Club |
| Queensborough Community College | Art and Design Development Club; Bangladesh Student Association; Chemistry Club; Creative Writing Club; Criminal Justice Club; Health Sciences Student Club |
| York College | CUNY Coalition for Students with Disabilities at York College; Muslim Student Organization; National Association of Black Accountants; York College Music Club; York College Nursing Club; York Student Occupational Therapy Association |

## Generated account and event data

- Each campus has a demo officer account (`<campus>_officer`) and member account (`<campus>_member`).
- BMCC retains the primary demo accounts: `officer` and `member`.
- Each campus has one event and one announcement for campus-filtered demos.
- BMCC has three events plus sample in-app/SMS/calendar delivery records.
- All user, contact, meeting, location, and event details are fictional demo data.

## Images and flyer fixture

- Clubs without a supplied mark use locally generated category SVG in `app/static/images/`.
- Twenty-nine clubs from the reference sheets use optimized WebP files in `app/static/images/logos/`. Those files are illustrative demo assets, not official club or CUNY logos. Each one is labeled “Illustrative” in discovery, search, recommendations, and club profiles, with alternative text and an emoji fallback if the file fails to load.
- The reference sheets contained exact duplicate images. Duplicate club artwork (a second drawing of a club that already had a logo) was not stored. Two sheet labels were not added as clubs because they are not in the directory: SMITH (Student Investment Fund) and Baruch Crypto Club.
- Verified names stay on the existing club records. No second row was created for a directory duplicate such as BMCC Photography Club.
- `tests/fixtures/sample_flyer.png` is a generated flyer used for OCR and review-flow tests.

## Logo verification and reuse

Club names for the WebP set were checked against the CUNY Student Organizations Directory on December 5, 2026 (same endpoint as above). A listing is the activity signal the directory provides; it does not publish a separate inactive flag. Directory spellings that differ from the display name, including the BMCC programming-club typo and the City Tech ASME row, are stored beside the asset in `ILLUSTRATIVE_LOGOS`.

The [CUNY media library guide](https://www.cuny.edu/website/cuny-wp-user-guide/media-library/) explains how staff insert files in the WordPress editor. It does not grant permission to reuse campus photography or every media-library file. Directory profile-picture URLs were therefore not downloaded or hotlinked. Attribution for the local marks is “Illustrative demo asset supplied for CUNY ClubHub. Not an official club, campus, or CUNY logo.”
