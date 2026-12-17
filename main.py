import os

ENTRY = """SUBJECTS:
1. {{first_name}}, quick idea for {{company}}'s {{pain_point}}
2. Saw {{trigger}} at {{company}} - worth a look?
3. {{result}} without {{usual_cost}}?

EMAIL:
Hi {{first_name}} - saw {{company}} just {{trigger: hired / launched / expanded}}, so {{pain_point}} is probably landing on your team right about now.

We help {{similar_companies}} get {{result}} with {{product}} in {{timeframe}}, without {{usual_cost_or_hassle}} - e.g. {{customer}}: {{metric}} in {{weeks}} weeks.

Open to 12 minutes Thursday 10:30 or 14:00? If not relevant, reply "no" and I'll close the loop.

- {{your_name}}

FOLLOW-UP (day 3):
Subject: Re: {{original_subject}}
{{first_name}}, floating this up - want me to send the 2-minute teardown for {{company}} instead of booking a call? A simple yes/no works."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
