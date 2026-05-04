# Simple Batch

ComfyUI custom nodes for generating every combination of multi-line text inputs and assembling them into prompts.

## Nodes

### Dynamic Batch Selector

Takes up to 3 multi-line text inputs and a tick number. The tick selects which line combination to output.

Lines cycle through all combinations, e.g., lines from input 1 cycle slowest while lines from input 3 cycle fastest.

3 outputs per input:
output_textN - current line string
index_N_int - current line index as int, starting with 0
index_N_str - current line index as str, starting with 0 (in case you need it, e.g. for name generation, to remove unnecessary int to str conversion)

### Prompt Template

Takes a multi-line text template and up to 5 string inputs. Replaces placeholders like `{a1}`, `{a2}` with the corresponding input values.

## Example Use Case

Generate images of the same subject with different face expressions in different environments.

1. Add an Int node (value 0) and connect it to the tick input of the Dynamic Batch Selector. Set the Int node to auto-increment.

2. In Dynamic Batch Selector, first text input (text1):

```
neutral
angry
sad
happy
```

3. Second text input (text2):

```
living room
bathroom
kitchen
```

4. In the Prompt Template node, input `text_template`:

```
Woman with {a1} face in the {a2}
```

Connect output_text1 and output_text2 from Dynamic Batch Selector to a1 and a2 in the Prompt Template.

5. Set the ComfyUI Batch Count (top right corner, near the Run button) to 12 (calculated as 4 x 3 = 12).

6. Click Run.

To re-run, manually set the tick Int node value back to 0.

![Example workflow](example.png)


