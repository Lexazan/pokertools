class DynamicBatchSelector:
    """Multi-text batch selector with tick-based line indexing."""

    CATEGORY = "Simple batch tools"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "tick": ("INT", {"default": 0, "min": 0, "max": 0x7FFF, "step": 1}),
                "text1": ("STRING", {"multiline": True, "dynamicPrompts": True}),
                "enable1": ("BOOLEAN", {"default": True, "widget": "toggle"}),
                "text2": ("STRING", {"multiline": True, "dynamicPrompts": True}),
                "enable2": ("BOOLEAN", {"default": True, "widget": "toggle"}),
                "text3": ("STRING", {"multiline": True, "dynamicPrompts": True}),
                "enable3": ("BOOLEAN", {"default": True, "widget": "toggle"}),
            },
        }

    RETURN_TYPES = (
        "STRING", "INT", "STRING",
        "STRING", "INT", "STRING",
        "STRING", "INT", "STRING",
    )
    RETURN_NAMES = (
        "output_text1", "index_1_int", "index_1_str",
        "output_text2", "index_2_int", "index_2_str",
        "output_text3", "index_3_int", "index_3_str",
    )
    FUNCTION = "execute"
    OUTPUT_NODE = False

    def execute(
        self,
        tick: int,
        text1: str,
        enable1: bool,
        text2: str,
        enable2: bool,
        text3: str,
        enable3: bool,
    ):
        lines1 = text1.split("\n") if text1 else []
        lines2 = text2.split("\n") if text2 else []
        lines3 = text3.split("\n") if text3 else []

        count1 = len(lines1) if enable1 else 1
        count2 = len(lines2) if enable2 else 1
        count3 = len(lines3) if enable3 else 1

        total = count1 * count2 * count3

        if 0 <= tick < total:
            rem = tick
            if count3 > 1:
                idx3 = rem % count3; rem //= count3
            else:
                idx3 = 0

            if count2 > 1:
                idx2 = rem % count2; rem //= count2
            else:
                idx2 = 0

            idx1 = rem % count1

            out1 = lines1[idx1] if enable1 else ""
            out2 = lines2[idx2] if enable2 else ""
            out3 = lines3[idx3] if enable3 else ""
        else:
            out1 = out2 = out3 = ""
            idx1 = idx2 = idx3 = 0

        return (out1, idx1, str(idx1), out2, idx2, str(idx2), out3, idx3, str(idx3))


class PromptTemplate:
    """Multi-line template string with variable substitution."""

    CATEGORY = "Simple batch tools"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text_template": ("STRING", {"multiline": True, "default": ""}),
                "a1": ("STRING", {"default": ""}),
                "a2": ("STRING", {"default": ""}),
                "a3": ("STRING", {"default": ""}),
                "a4": ("STRING", {"default": ""}),
                "a5": ("STRING", {"default": ""}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("output",)
    FUNCTION = "execute"
    OUTPUT_NODE = False

    def execute(
        self,
        text_template: str,
        a1: str,
        a2: str,
        a3: str,
        a4: str,
        a5: str,
    ):
        result = text_template
        result = result.replace("{a1}", a1)
        result = result.replace("{a2}", a2)
        result = result.replace("{a3}", a3)
        result = result.replace("{a4}", a4)
        result = result.replace("{a5}", a5)
        return (result,)


NODE_CLASS_MAPPINGS = {
    "DynamicBatchSelector": DynamicBatchSelector,
    "PromptTemplate": PromptTemplate,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DynamicBatchSelector": "Dynamic Batch Selector x3",
    "PromptTemplate": "Prompt Template x5",
}
