WATSON 170 — Kaggle OCR census measured: runtime absent, deps present, vendoring priced

Method: OWF working guide loop. STUCK AT was: SETTLE on Kaggle -- the screen channel executes
locally but whether its instrument exists in the scoring habitat was never measured.

SEARCHED (measured, three private smoke kernels, push only, no competition submission):
  thezetaproject/tether-smoke-ocr-20261217{,b,c}, all COMPLETE, enable_internet=false:
    python 3.13.18, Linux x86_64 glibc 2.39
    PRESENT  numpy 2.1.3, Pillow 13.0.0, cv2 4.14.0, flatbuffers 25.12.19,
             google.protobuf 7.36.2, packaging 26.3, sympy 1.14.0
    PRESENT  tesseract binary /usr/bin/tesseract, pytesseract 0.3.13, easyocr 1.7.2
    ABSENT   onnxruntime, openvino, sumoocr
  Kit wheels (competition-data/kit/wheels) carry only playwright + deps: no runtime there either.
  Tesseract on clean rendered text: exact words, word conf 95.3-96.8 (clean print, not a game font).

ROUTE options, priced, never merged:
  INWARD (extend the instrument we hold): vendor sumoocr (package + models, 1.93 MB measured
  locally) + onnxruntime wheel for this exact habitat -- downloaded to staging:
  onnxruntime-1.28.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl, 19,214,329 bytes.
  All wheel deps measured PRESENT above, so install is --no-index --no-deps. Risks named:
  protobuf 7.36.2 on the image vs wheel expectations (settled only by a smoke that installs
  and runs), Kaggle dataset handling of a .whl file (settled by the notebook manifest check),
  startup budget (wheel install inside cell 0/1 time, measured by the smoke).
  OUTWARD (a frame whose closure differs): tesseract/pytesseract, already in the habitat.
  Predicted shape: printed words + per-word confidence through the same reader interface --
  but a different instrument in Kaggle than locally, and its reading of stylized game fonts is
  unmeasured. Fallback only, named not adopted.

PRE-REGISTERED NEXT L1 (vendoring, one change):
  DECIDES: if a smoke kernel with the vendor dataset attached is COMPLETE and its OCR output
  file shows the test words at conf >= 0.5 -> the notebook startup installs the wheel and puts
  the vendored sumoocr on sys.path; if it fails (unpack, install, protobuf, or empty OCR) ->
  bank the failure with its stage and pre-register the tesseract fallback instead. Not both.
  FORM: a separate vendor dataset (wheel + sumoocr package + marker with sha256), NOT a
  19 MB binary committed to git history; dataset version verified through the API before use.
  PRECONDITION: new dataset version published; smoke kernel is private, no competition source,
  no submission spent on the smoke itself.
  TREATMENT-EXECUTED: smoke output must contain OCR words, and a later local/Kaggle run must
  report screen_reads > 0 with receipts carrying score/dscore -- "present and inert" is the
  absent treatment one level subtler.
  REFUTER: smoke COMPLETE with empty OCR, or manifest check failing on the wheel file --
  either banks vendoring as failed at that stage; no claim that the channel runs on Kaggle
  until a scored kernel's own receipts show it.

No agent code changed by this record. The daily spread slots continue to abstain on Kaggle
until the vendoring L1 above faces its refuter.

OUTCOME (pipeline improvement loop tick 2, 2026-12-17; DECIDES branch taken: PASS):
  Vendor dataset `thezetaproject/tether-arc-agent-vendor` v1 published and API-verified
  (vendor.zip 20.5 MB: onnxruntime 1.28.0 cp313 wheel sha256 54fa221d... + sumoocr 1.0.0).
  Smoke `tether-smoke-vendor-20261217b` COMPLETE: Kaggle UNPACKED vendor.zip into the mount
  itself (`vendor/` dir present -- the notebook's folder path works as-is), pip install
  --no-index --no-deps rc=0, onnxruntime 1.28.0, vendored sumoocr constructed, OCR reads
  'PRESS SPACE TO START' and 'Score: 12' at conf 1.0. Refuter not met at any stage
  (unpack/install/protobuf/empty-OCR all passed; protobuf 7.36.2 on the image is fine).
  Local ground with --vendor-ds mounted: cell 1 manifest-checks the vendor copy, sumoocr
  loads from WORK/vendor, 67 turns 0 refused, score rows 63/67, starter rows 8, scored
  positives 13 -- treatment executed through the vendored path (counter max 53 here vs 35
  in the previous scheduled run is panel variance, not a vendor effect: same instrument).
  Adopted: notebook startup binds TETHER_VENDOR when attached (guarded; absent = abstains,
  byte-identical), run_local gains --vendor-ds. Retest slots must attach the vendor dataset
  to actually execute the screen channel on Kaggle -- until a scored kernel's own receipts
  show score/dscore, the Kaggle execution claim stays at smoke grade.
