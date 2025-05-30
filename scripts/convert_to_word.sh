#!/bin/bash

# Convert Markdown Documentation to Word Format using Pandoc
# Converts the requirements, design, and implementation plan documents to .docx format

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script directory and project paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DOCS_DIR="$PROJECT_ROOT/docs"
OUTPUT_DIR="$DOCS_DIR/word"

echo -e "${BLUE}Prisma to Wiz Migration Documentation Converter${NC}"
echo -e "${BLUE}================================================${NC}"
echo ""

# Check if pandoc is installed
if ! command -v pandoc &> /dev/null; then
    echo -e "${RED}Error: pandoc is not installed${NC}"
    echo -e "${YELLOW}To install pandoc:${NC}"
    echo -e "  macOS: ${GREEN}brew install pandoc${NC}"
    echo -e "  Ubuntu/Debian: ${GREEN}sudo apt-get install pandoc${NC}"
    echo -e "  Windows: Download from https://pandoc.org/installing.html"
    exit 1
fi

# Create output directory
echo -e "${BLUE}Creating output directory...${NC}"
mkdir -p "$OUTPUT_DIR"

# List of markdown files to convert
declare -a MARKDOWN_FILES=(
    "REQUIREMENTS.md"
    "DESIGN.md" 
    "IMPLEMENTATION_PLAN.md"
)

# Pandoc options for professional Word output
PANDOC_OPTIONS=(
    "--from=markdown"
    "--to=docx"
    "--reference-doc=$SCRIPT_DIR/reference.docx"
    "--table-of-contents"
    "--toc-depth=3"
    "--highlight-style=tango"
    "--number-sections"
    "--standalone"
)

echo -e "${BLUE}Converting markdown files to Word format...${NC}"
echo ""

# Convert each markdown file
for md_file in "${MARKDOWN_FILES[@]}"; do
    input_file="$DOCS_DIR/$md_file"
    output_file="$OUTPUT_DIR/${md_file%.md}.docx"
    
    if [[ -f "$input_file" ]]; then
        echo -e "${YELLOW}Converting: ${md_file}${NC}"
        
        # Remove reference doc option if it doesn't exist
        if [[ ! -f "$SCRIPT_DIR/reference.docx" ]]; then
            PANDOC_CMD=(pandoc "${PANDOC_OPTIONS[@]}" "$input_file" -o "$output_file")
            # Remove the reference-doc option
            PANDOC_CMD=("${PANDOC_CMD[@]/--reference-doc=*}")
        else
            PANDOC_CMD=(pandoc "${PANDOC_OPTIONS[@]}" "$input_file" -o "$output_file")
        fi
        
        # Execute pandoc conversion
        if "${PANDOC_CMD[@]}" 2>/dev/null; then
            echo -e "${GREEN}✓ Successfully converted: ${md_file%.md}.docx${NC}"
        else
            echo -e "${RED}✗ Failed to convert: $md_file${NC}"
            # Try without some options that might cause issues
            echo -e "${YELLOW}  Retrying with basic options...${NC}"
            if pandoc --from=markdown --to=docx --standalone "$input_file" -o "$output_file"; then
                echo -e "${GREEN}✓ Successfully converted with basic options: ${md_file%.md}.docx${NC}"
            else
                echo -e "${RED}✗ Failed completely: $md_file${NC}"
            fi
        fi
    else
        echo -e "${RED}✗ File not found: $input_file${NC}"
    fi
    echo ""
done

# Create a comprehensive document combining all sections
echo -e "${BLUE}Creating comprehensive migration documentation...${NC}"
COMBINED_FILE="$OUTPUT_DIR/Prisma_to_Wiz_Migration_Complete_Documentation.docx"

# Create temporary combined markdown file
TEMP_MD="$OUTPUT_DIR/temp_combined.md"
cat > "$TEMP_MD" << 'EOF'
---
title: "Prisma Cloud to Wiz Migration Platform - Complete Documentation Package"
author: "Rex-AI-Palooza Engineering Team - Accenture Security"
date: "May 30, 2025"
toc: true
toc-depth: 3
---

# Prisma Cloud to Wiz Migration Platform
## Complete Documentation Package

**Document Version**: 1.0  
**Date**: May 30, 2025  
**Organization**: Accenture Security  
**Project Team**: Rex-AI-Palooza Engineering Team  

---

EOF

# Append each document with section breaks
for md_file in "${MARKDOWN_FILES[@]}"; do
    input_file="$DOCS_DIR/$md_file"
    if [[ -f "$input_file" ]]; then
        echo "" >> "$TEMP_MD"
        echo "\\newpage" >> "$TEMP_MD"
        echo "" >> "$TEMP_MD"
        
        # Add section header
        case "$md_file" in
            "REQUIREMENTS.md")
                echo "# PART I: REQUIREMENTS DOCUMENT" >> "$TEMP_MD"
                ;;
            "DESIGN.md") 
                echo "# PART II: TECHNICAL DESIGN DOCUMENT" >> "$TEMP_MD"
                ;;
            "IMPLEMENTATION_PLAN.md")
                echo "# PART III: IMPLEMENTATION PLAN" >> "$TEMP_MD"
                ;;
        esac
        
        echo "" >> "$TEMP_MD"
        
        # Append file content, adjusting heading levels
        sed 's/^# /## /g; s/^## /### /g; s/^### /#### /g; s/^#### /##### /g; s/^##### /####### /g' "$input_file" >> "$TEMP_MD"
    fi
done

# Convert combined document
echo -e "${YELLOW}Converting combined documentation...${NC}"
if pandoc --from=markdown --to=docx --table-of-contents --toc-depth=3 --number-sections --standalone "$TEMP_MD" -o "$COMBINED_FILE"; then
    echo -e "${GREEN}✓ Successfully created: Prisma_to_Wiz_Migration_Complete_Documentation.docx${NC}"
else
    echo -e "${RED}✗ Failed to create combined documentation${NC}"
fi

# Clean up temporary file
rm -f "$TEMP_MD"

echo ""
echo -e "${GREEN}Conversion completed successfully!${NC}"
echo -e "${BLUE}Output directory: ${OUTPUT_DIR}${NC}"
echo ""
echo -e "${YELLOW}Generated Word documents:${NC}"

# List generated files
for docx_file in "$OUTPUT_DIR"/*.docx; do
    if [[ -f "$docx_file" ]]; then
        filename=$(basename "$docx_file")
        filesize=$(ls -lh "$docx_file" | awk '{print $5}')
        echo -e "  ${GREEN}✓${NC} $filename ${BLUE}(${filesize})${NC}"
    fi
done

echo ""
echo -e "${BLUE}Documentation package ready for distribution!${NC}"

# Optionally open the output directory
if command -v open &> /dev/null; then
    echo -e "${YELLOW}Opening output directory...${NC}"
    open "$OUTPUT_DIR"
elif command -v xdg-open &> /dev/null; then
    echo -e "${YELLOW}Opening output directory...${NC}"
    xdg-open "$OUTPUT_DIR"
fi
