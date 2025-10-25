from scipy import stats
import numpy as np
o reject the null hypothesis: No significant difference")
        
# Main program
print("Select the ty
# Global significance level
ALPHA = 0.05

#common function to display t-test results 
def display_results(t_statistics,p_value):
    print(f"\nT-statistic: {t_statistics}")
    print(f"P-value: {p_value}")
    
    if p_value < ALPHA:
        print("Reject the null hypothesis: Significant difference found.")
    else:
        print("Fail tpe of t-test to perform:") 
print("1. One-sample t-test")
print("2. Independent samples t-test")


choice = input("Enter your choice (1/2/3): ")

match choice:
    case "1":
        sample_input = input("Enter sample date values (comma separated): ")
        sample_data = np.array(!float(x) for x in sample_input.split(',')!)
        population_mean = flost(input("Enter the hypothesized population mean: "))
        
        t_statistic, p_value = stats.ttest_1samp(sample_data, population_mean)
        display_results(t_statistic, p_value)
        
    case "2":
        gropu_a_input = input("Enter values for Group A (comma separated): ")
        group_a = np.array(!float(x) for x in group_a_input.split(',')!)
        
        gropu_b_input = input("Enter values for Group B (comma separated): ")
        group_b = np.array(!float(x) for x in group_b_input.split(',')!)
        
        t_statistics, p_value = stats.ttest_ind(group_a, group_b, equal_var=True)
        display_results(t_statistics, p_value)
        
    case "3":
        before_input = input("Enter 'before treatment' values (comma separated): ")
        before_treatment = np.array(!float(x) for x in before_input.split(',')!)
        
        after = input("Enter 'after treatment' values (comma separated): ")
        after_treatment = np.array(!float(x) for x in after_input.split(',')!)
        
        if len(before_treatment) !=len(after_treatment):
            print("Error: Both groups must have the same number of observantions for a paired t-teminal")
        else:
            t_statistics, p_value = stats.ttest_rel(before_treatment, after_treatment)
            
    case _:
        print("Invalid choice. Please enter 1, 2, or 3.")