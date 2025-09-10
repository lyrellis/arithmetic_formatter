# Define main function, hides answers by default
def arithmetic_arranger(problems, show_answers=False):
    
    # Too many problems error
    if len(problems) > 5:
        return 'Error: Too many problems.'

    # Initialize some variables
    line1_list = []
    line2_list = []
    line3_list = []
    line4_list = []

    # Iterate through each problem
    for problem in problems:
        
        def split(index):
            return problem.split(' ')[index]

        # Too many digits error
        max_digit_length = max(len(split(0)), len(split(2)))
        if max_digit_length > 4:
            return 'Error: Numbers cannot be more than four digits.'

        # Input is not a number error
        elif (split(0).isnumeric() == False) or (split(2).isnumeric() == False):
            return 'Error: Numbers must only contain digits.'

        else:
            line1_list.append(f"{split(0) : >{max_digit_length + 2}}") # Append first term toline1_list, right align and fill space

            line2_list.append(f"{split(1)} {split(2) : >{max_digit_length}}") # Append operator and second term in line2_list, right align and fill space

            line3_list.append('-'*(max_digit_length+2)) # Append ---- to line3_list, fill space

            if problem.split(' ')[1] == '+': # Check for valid operator, +
                line4_list.append(f"{int(split(0)) + int(split(2)) : >{max_digit_length + 2}}") # Append solution to line4_list
            elif problem.split(' ')[1] == '-': # Check for valid operator, -
                line4_list.append(f"{int(split(0)) - int(split(2)) : >{max_digit_length + 2}}") # Append solution to line4_list
            else: # Invalid operator error
                return "Error: Operator must be '+' or '-'."

    # Output for show_answers == True
    if show_answers == True:
        return str("{}\n{}\n{}\n{}".format(
            '    '.join(line1_list),
            '    '.join(line2_list),
            '    '.join(line3_list),
            '    '.join(line4_list)
        ))
    
    # Output for show_answers == False
    elif show_answers == False:
        return str("{}\n{}\n{}".format(
        '    '.join(line1_list),
        '    '.join(line2_list),
        '    '.join(line3_list)
        ))

# Example input
print(f'{arithmetic_arranger(["98 + 35", "3801 - 2", "45 + 43", "123 + 49"], True)}')