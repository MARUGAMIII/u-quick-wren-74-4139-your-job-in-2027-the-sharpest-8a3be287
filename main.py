"""Your Job in 2027: The Sharpest Line.

Shortlist weighed against the judge brief (specific job, insider detail,
single beat, tight language, earned claim):

- Expert witness swearing by AI-invented studies: true and chilling, but
  hallucination jokes will crowd the field (lawyers, librarians, students).
- Pollsters polling AI voters who agree with the sponsor: earned forecast
  (nonresponse, synthetic respondents), but less visual on first read.
- Catholic priests assigning Hail Marys for chatbot-absolved sins: tightest
  line, but the job itself barely changes; AI acts offstage.
- Tattoo artists covering misspelled Latin: vivid permanence joke, but AI
  image text may stop misspelling by 2027, weakening plausibility.
- Funeral directors upselling voice clones: two real trends collide
  (grief voice clones, casket upselling) in one grotesque image, with the
  punch word last. Chosen.

Revision: cut "so mourners can hear" (padding; the voice clone already
implies grandma speaks) and contract "she is" for joke rhythm. A price
tag ("$9,000 casket") was rejected as invented detail; "deluxe" is the
sales euphemism that carries the upsell roast.
"""

import os

ENTRY = (
    "By 2027, funeral directors will upsell AI voice clones so grandma "
    "can approve the deluxe casket she's lying in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.isascii()
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
