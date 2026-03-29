# Remove Hidden Attribute

Remove the Windows Hidden (H) attribute from a file or folder.

## Arguments

- `$ARGUMENTS` - The full absolute path to the file or folder to unhide

## Instructions

1. Run `attrib` on the target path to check current attributes
2. If the `H` (Hidden) attribute is present, remove it with `attrib -H "<path>"`
3. If the target is a directory and the user wants to unhide contents recursively, use `attrib -H /S /D "<path>\*"`
4. Verify the attribute was removed by running `attrib` again
5. Report the result to the user

## Example Usage

```
/remove-hidden G:\path\to\hidden\folder
/remove-hidden G:\path\to\hidden\file.txt
```
