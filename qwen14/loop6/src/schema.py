"""Answer format shared by every system (baselines, runs, agent); evaluation.py reads it."""

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "latin_form": {"type": "string"},
        "accent_justification": {"type": "string"},
        "steps": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "step": {"type": "integer"},
                    "date": {"type": "string"},
                    "period": {
                        "type": "object",
                        "properties": {"start": {"type": "integer"}, "end": {"type": "integer"}},
                        "required": ["start", "end"],
                        "additionalProperties": False,
                    },
                    "form": {"type": "string"},
                    "explanation": {"type": "string"},
                },
                "required": ["step", "date", "period", "form", "explanation"],
                "additionalProperties": False,
            },
        },
        "final_form": {"type": "string"},
    },
    "required": ["latin_form", "accent_justification", "steps", "final_form"],
    "additionalProperties": False,
}
