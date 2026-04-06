import pandas as pd
import math

# Calculate the entropy of a dataset
def calculate_entropy(data, target_col):
    entropy = 0
    total_rows = len(data)
    # Get counts of unique values in the target column
    target_counts = data[target_col].value_counts()
    for count in target_counts:
        probability = count / total_rows
        entropy -= probability * math.log2(probability)
    return entropy

# Calculate Information Gain for splitting on a specific attribute
def calculate_information_gain(data, attribute_name, target_col):
    # Total entropy before split
    total_entropy = calculate_entropy(data, target_col)
    
    # Calculate weighted entropy after split
    values = data[attribute_name].value_counts()
    weighted_entropy = 0
    total_rows = len(data)
    
    for value, count in values.items():
        subset = data[data[attribute_name] == value]
        subset_entropy = calculate_entropy(subset, target_col)
        weighted_entropy += (count / total_rows) * subset_entropy
        
    information_gain = total_entropy - weighted_entropy
    return information_gain

# Recursive ID3 training method
def id3(data, features, target_col):
    # Base cases:
    # 1. All target values are the same, return that value as a leaf node
    unique_targets = data[target_col].unique()
    if len(unique_targets) == 1:
        return unique_targets[0]
        
    # 2. No features left to split on, return the majority class as leaf
    if len(features) == 0:
        return data[target_col].mode()[0]
        
    # Find the feature with the highest information gain
    best_feature = None
    max_gain = -1
    
    for feature in features:
        gain = calculate_information_gain(data, feature, target_col)
        if gain > max_gain:
            max_gain = gain
            best_feature = feature
            
    # Create the tree with the best feature as root
    tree = {best_feature: {}}
    
    # Remove the split feature from the list of available features
    remaining_features = [f for f in features if f != best_feature]
    
    # Recursively build branches for each unique value of the best feature
    for value in data[best_feature].unique():
        subset = data[data[best_feature] == value]
        
        # Recursively call id3 for subset
        # If subset is entirely empty after processing, we map it to majority class, 
        # but pandas value_counts guarantees it's not empty here.
        subtree = id3(subset, remaining_features, target_col)
        tree[best_feature][value] = subtree
        
    return tree

# Visualizer for the generated nested dictionary tree
def print_tree(tree, indent=""):
    if not isinstance(tree, dict):
        print(indent + "=> Class:", tree)
        return
        
    for node, branches in tree.items():
        print(indent + f"[{node}]")
        for value, subtree in branches.items():
            print(indent + "  |-- " + str(value))
            print_tree(subtree, indent + "  |   ")


if __name__ == "__main__":
    # Load dataset using absolute path supplied
    csv_file = r"C:\Users\Admin\OneDrive\Desktop\AML LAB\PlayTennis.csv"
    print(f"Loading data from: {csv_file}\n")
    
    try:
        df = pd.read_csv(csv_file)
        
        # In PlayTennis, the last column is the Target Label ('Play Tennis')
        target_column = df.columns[-1]
        feature_columns = list(df.columns[:-1])
        
        print("Dataset successfully loaded!")
        print(f"Features available for splitting: {feature_columns}")
        print(f"Target Attribute: {target_column}\n")
        
        # Build the Decision Tree recursively
        decision_tree = id3(df, feature_columns, target_column)
        
        print("Generated ID3 Decision Tree:")
        print("=" * 40)
        print_tree(decision_tree)
        print("=" * 40)
        
    except FileNotFoundError:
        print(f"Could not find the dataset at {csv_file}. Make sure the path is correct.")
    except Exception as e:
        print(f"An error occurred: {e}")
