        .data
prompt: .string "Enter two integers: "
result: .string "Sum: %d\n"
a:      .word 0
b:      .word 0

        .text
        .globl _start
_start:
        la      a0, prompt     
        li      a7, 4          
        ecall                  


        li      a7, 5         
        ecall                  
        sw      a0, a          


        li      a7, 5          
        ecall                  
        sw      a0, b          


        lw      t0, a          
        lw      t1, b          


        add     t2, t0, t1     


        la      a0, result    
        li      a7, 4          
        ecall                  


        mv      a0, t2         
        li      a7, 1          
        ecall                  


        li      a7, 10        
        ecall                  
