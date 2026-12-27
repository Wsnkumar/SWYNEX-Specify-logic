# VLSI Digital Controller – Logic Specification

## Project objective
Specify and validate a small digital controller using reset, enable, and two one-bit inputs.

## Logic assumption
The learning guide does not prescribe a Boolean function. This project uses the following explicit example assumption:

`output_y = (~reset) & enable & input_a & input_b`

- `reset` is active-high and has priority.
- The design is combinational; no clocked state is implemented.
- Inputs are one-bit binary values (0 or 1).
- A missing or non-binary input is invalid and must be rejected by the Python validator.

## Folder structure
- `data/`: input dataset, data dictionary, full truth table, validation template.
- `rtl/`: synthesizable Verilog design.
- `verification/`: Verilog testbench and Python CSV validator.
- `results/`: generated validation report.
- `docs/`: project documentation PDF.

## Run the Python validation
From the project root:
`python verification/validate_controller.py`

The output is written to `results/validation-results.csv`.

## Run the Verilog simulation
Using Icarus Verilog:
`iverilog -o controller_sim rtl/digital_controller.v verification/tb_digital_controller.v`
`vvp controller_sim`

Expected result: all 16 combinations pass.

## Validation cases
1. Normal: reset=0, enable=1, A=1, B=1 -> output 1.
2. Reset: reset=1, enable=1, A=1, B=1 -> output 0.
3. Missing input: blank input must be rejected.
4. Constraint violation: enable=2 must be rejected.

## Important
The CSV practice data is synthetic and generated for this example. Replace it with the internship-provided `practice-data.csv` only after checking its schema. Preserve the original input, work on a separate copy, and record any changes. Do not use real credentials or personal information.
