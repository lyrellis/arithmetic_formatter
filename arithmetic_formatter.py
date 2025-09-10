def arithmetic_arranger(problems, show_answers=False):
    
    # Too many problems error
    if len(problems) > 5:
        return 'Error: Too many problems.'

    # Initialize Variables
    line1_list = []
    line2_list = []
    line3_list = []
    line4_list = []

    # Iterate through each problem
    for problem in problems:

        # Too many digits error
        max_digit_length = max(len(problem.split(' ')[0]), len(problem.split(' ')[2]))
        if max_digit_length > 4:
            return 'Error: Numbers cannot be more than four digits.'

        # Input is not a number error
        elif (problem.split(' ')[0].isnumeric() == False) or (problem.split(' ')[2].isnumeric() == False):
            return 'Error: Numbers must only contain digits.'

        else:
            line1_list.append(f"{problem.split(' ')[0] : >{max_digit_length + 2}}")

            line2_list.append(f"{problem.split(' ')[1]} {problem.split(' ')[2] : >{max_digit_length}}")

            line3_list.append('-'*(max_digit_length+2))

            if problem.split(' ')[1] == '+': # Check for valid operator
                line4_list.append(f"{int(problem.split(' ')[0]) + int(problem.split(' ')[2]) : >{max_digit_length + 2}}")
            elif problem.split(' ')[1] == '-': # Check for valid operator
                line4_list.append(f"{int(problem.split(' ')[0]) - int(problem.split(' ')[2]) : >{max_digit_length + 2}}")
            else: # Invalid operator error
                return "Error: Operator must be '+' or '-'."

    # Output for show_answers=True
    if show_answers == True:
        return str("{}\n{}\n{}\n{}".format(
            '    '.join(line1_list),
            '    '.join(line2_list),
            '    '.join(line3_list),
            '    '.join(line4_list)
        ))
    elif show_answers == False:
        return str("{}\n{}\n{}".format(
        '    '.join(line1_list),
        '    '.join(line2_list),
        '    '.join(line3_list)
        ))

print(f'{arithmetic_arranger(["98 + 35", "3801 - 2", "45 + 43", "123 + 49"], True)}')