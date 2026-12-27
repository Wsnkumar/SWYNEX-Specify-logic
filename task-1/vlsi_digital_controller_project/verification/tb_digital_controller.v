`timescale 1ns/1ps
module tb_digital_controller;
    reg reset, enable, input_a, input_b;
    wire output_y;
    integer r, e, a, b;
    integer errors = 0;

    digital_controller dut(
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b),
        .output_y(output_y)
    );

    initial begin
        for (r=0; r<=1; r=r+1)
        for (e=0; e<=1; e=e+1)
        for (a=0; a<=1; a=a+1)
        for (b=0; b<=1; b=b+1) begin
            reset=r; enable=e; input_a=a; input_b=b;
            #10;
            if (output_y !== ((!r) & e & a & b)) begin
                $display("FAIL reset=%0d enable=%0d a=%0d b=%0d y=%0d",
                         r,e,a,b,output_y);
                errors = errors + 1;
            end else begin
                $display("PASS reset=%0d enable=%0d a=%0d b=%0d y=%0d",
                         r,e,a,b,output_y);
            end
        end
        if (errors == 0) $display("ALL 16 TESTS PASSED");
        else $display("%0d TESTS FAILED", errors);
        $finish;
    end
endmodule
