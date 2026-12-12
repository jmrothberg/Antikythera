# Reproduce the model and measurements

The rendered HTML, GLB, plates and manuals are ready to use. These instructions are for regenerating them. Run from the repository root. Generated outputs are overwritten, so work in a separate checkout if you intend to keep the originals.

## Geometry and tests

The supplied environment used Python 3.12 on macOS ARM64. The installed library versions are listed in [requirements.txt](requirements.txt). The mesh generator uses Shapely for profiles, Manifold for solid operations and trimesh for mesh handling. No downloaded reconstruction supplies any mesh.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p tmp
python Tools/build.py
python Tools/kinematics.py > Validation/kinematics.txt
python Tools/check.py > Validation/Mesh-tests.txt
python Tools/plates.py
```

The data structure for each part includes its assembly origin, gear module where applicable, group, dimensions and print pose. The viewer uses these origins. The STL files have a centred bed pose and are not intended to open in assembled positions. The GLB uses metres and the print files use millimetres.

The primary builder selects the second ratio when run from the Variant228 project root. On any platform, use the same four Python scripts copied under Variant228/Tools and run them from Variant228 with the EP.json file copied into Variant228/Evidence. Return to the project root before running `python Tools/audit.py`. The audit does not require the large scans.

## Slicing

The slice test expects Bambu Studio at /Applications/BambuStudio.app with the system profiles for the X1 Carbon 0.4 nozzle, 0.16 mm Optimal and Generic PLA. It creates temporary machine and process files in tmp and runs the local CLI without uploading or sending to a printer. The trial used version 02.09.02.62. Other versions may use different profile names or G-code metadata.

```sh
python Tools/slice.py ''
python Tools/verify.py
bash Tools/compare.sh
python Tools/audit.py
```

The comparison script regenerates the alternate geometry and plates, then runs the same slicer and verification. Each 3MF is an independent build plate containing named, positioned geometry. Select the matching process in the GUI. The slice estimates are not guaranteed job times.

## Reanalyse the images

Run `bash Tools/fetch.sh` with the environment activated. This retrieves about 3.2 GB of source archives from Harvard Dataverse outside Git and checks both MD5 values against the dataset metadata. A network connection, curl and available disk space are required. The scripts extract the selected images and regenerate the CSV files. The small [hole table](Evidence/holes.tab) is already included. Its source is [Dataverse file 3407326](https://dataverse.harvard.edu/api/access/datafile/3407326). The image analysis uses pixel coordinates referenced to the top left corner of the TIFF. See [credits](THIRD_PARTY.md).

## Browser and documents

The browser build needs Node.js, npm, the extracted CT and projection PNGs and the two generated sets of parts. If the alternate builder source is absent, copy Tools/build.py and Tools/kinematics.py to Variant228/Tools and Evidence/EP.json to Variant228/Evidence first.

```sh
npm ci --prefix Tools
bash Tools/viewers.sh
node Tools/test.cjs
node Tools/case-test.cjs
node Tools/front-preview.cjs
python Tools/templates.py
python Tools/research.py
python Tools/pdfcheck.py Workshop Templates Research
```

The web editions use separate geometry (`mechanism.js`) and a shared renderer (`viewer.js`) so link previews can read the small HTML page. Both editions also build a self-contained `Antikythera-offline.html`. The preview script captures the front view, its social image and the app icon directly from the renderer.

The headless browser checks expect Chrome at its standard macOS path. The case test checks both editions, four PDF paths, five inscription panels, mobile sizing, the year 11 repeat, the shared front view, the default open view, switching the case on each face, a half-turn drag and the single-turn control. It captures the case images for page 9 of the research report and page 12 of Workshop. The document source uses Arial, Georgia and Courier New from the local macOS supplemental fonts. The final check uses pdftoppm. The comparison script and documentation are development tools. No such dependencies are needed to run the HTML.

## Reading the outputs

- [Gear contacts](Validation/mesh.csv) test 72 phases per pair over one tooth pitch. The listed gap is the unloaded space when the ideal teeth are centred.
- [Kinematics](Validation/kinematics.txt) contains the maximum residuals of the moving centre distances, pin and mesh equations. The check is independent of the JavaScript renderer.
- [Search results](Validation/node-search.csv) vary integer counts on a fixed frame under two module ranges. They are a sensitivity study with modern constraints.
- [Image periods](Evidence/periods.csv) include all tested centres. The largest response on a broken rim can vary sharply with centre choice.
- [Eclipse data](Evidence/EP.json) encode Table 5 of Iversen and Jones. Uppercase is unbracketed, lowercase bracketed and ? a possible solar indication. Only nonempty cells are listed.
