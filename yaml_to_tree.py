#!/usr/bin/env python3

import yaml
import argparse
from graphviz import Digraph
import sys


def parse_yaml(file_path):
    """Parse YAML file and return the data structure."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
        return data
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Error parsing YAML: {e}")
        sys.exit(1)


def add_nodes_edges(graph, parent_name, data, node_counter):
    """
    Recursively traverse the YAML structure and add nodes and edges to the graph.
    
    Args:
        graph: Graphviz Digraph object
        parent_name: Name of the parent node
        data: Current level of data structure (dict or None)
        node_counter: Counter to generate unique node IDs
    
    Returns:
        Updated node_counter
    """
    if data is None:
        return node_counter
    
    if isinstance(data, dict):
        for key, value in data.items():
            node_id = f"node_{node_counter[0]}"
            node_counter[0] += 1
            
            graph.node(node_id, label=key, shape='box', style='rounded,filled', 
                      fillcolor='lightblue', fontname='Arial')
            
            if parent_name:
                graph.edge(parent_name, node_id)
            
            node_counter = add_nodes_edges(graph, node_id, value, node_counter)
    
    return node_counter


def create_tree_diagram(data, output_file='tree_diagram', format='png'):
    """
    Create a tree diagram from the parsed YAML data.
    
    Args:
        data: Parsed YAML data structure
        output_file: Output file name (without extension)
        format: Output format (png, pdf, svg, etc.)
    
    Returns:
        Path to the generated file
    """
    graph = Digraph(comment='YAML Tree Diagram', format=format)
    
    graph.attr(rankdir='TB')
    graph.attr('node', fontsize='10')
    graph.attr('edge', color='gray')
    graph.attr(dpi='300')
    
    node_counter = [0]
    
    if isinstance(data, dict):
        for root_key, root_value in data.items():
            root_id = f"node_{node_counter[0]}"
            node_counter[0] += 1
            
            graph.node(root_id, label=root_key, shape='box', style='rounded,filled',
                      fillcolor='lightcoral', fontname='Arial', fontsize='12')
            
            add_nodes_edges(graph, root_id, root_value, node_counter)
    
    try:
        output_path = graph.render(output_file, cleanup=True)
        return output_path
    except Exception as e:
        print(f"Error rendering graph: {e}")
        print("Make sure Graphviz is installed on your system.")
        print("Install with: sudo apt-get install graphviz (Linux) or brew install graphviz (Mac)")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Convert YAML hierarchical data to a tree diagram image.'
    )
    parser.add_argument(
        'yaml_file',
        help='Path to the YAML file to convert'
    )
    parser.add_argument(
        '-o', '--output',
        default='tree_diagram',
        help='Output file name (without extension, default: tree_diagram)'
    )
    parser.add_argument(
        '-f', '--format',
        default='png',
        choices=['png', 'pdf', 'svg', 'jpg'],
        help='Output format (default: png)'
    )
    
    args = parser.parse_args()
    
    print(f"Reading YAML file: {args.yaml_file}")
    data = parse_yaml(args.yaml_file)
    
    print("Generating tree diagram...")
    output_path = create_tree_diagram(data, args.output, args.format)
    
    print(f"✓ Tree diagram created successfully: {output_path}")


if __name__ == '__main__':
    main()
