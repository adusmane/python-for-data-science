#!/bin/bash
# run_all_tests.sh - Run all exercises tests

# Colors for better output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color
SEPARATOR="========================================"

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo -e "${BLUE}Training Piscine Python for Data Science - Array${NC}"
echo -e "${BLUE}Running all tests...${NC}\n"

# Counter for passed/failed
TOTAL=0
PASSED=0
FAILED=0

# Function to run a test
run_test() {
    local exercise=$1
    local command=$2
    local description=$3
    
    echo -e "${YELLOW}${SEPARATOR}${NC}"
    echo -e "${BLUE}Testing $exercise: $description${NC}"
    echo -e "${YELLOW}${SEPARATOR}${NC}"
    
    TOTAL=$((TOTAL + 1))
    
    # Change to script directory before running commands
    cd "$SCRIPT_DIR"
    
    if eval $command 2>&1; then
        echo -e "${GREEN}✓ $exercise PASSED${NC}\n"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "${RED}✗ $exercise FAILED${NC}\n"
        FAILED=$((FAILED + 1))
        return 1
    fi
}

# Check if directories exist
check_directory() {
    if [ ! -d "$1" ]; then
        echo -e "${RED}Error: Directory $1 not found${NC}"
        return 1
    fi
    return 0
}

# Check if image files exist
check_image() {
    if [ ! -f "$1" ]; then
        echo -e "${YELLOW}Warning: Image $1 not found${NC}"
        echo -e "${YELLOW}Tests may fail if image is required${NC}"
        return 1
    fi
    return 0
}

# Main script starts here
echo -e "${BLUE}Checking environment...${NC}"

# Check Python version
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '(?<=Python )\d+\.\d+')
    if [[ "$PYTHON_VERSION" == "3.10"* ]]; then
        echo -e "${GREEN}✓ Python version: $PYTHON_VERSION${NC}"
    else
        echo -e "${YELLOW}Warning: Python version is $PYTHON_VERSION, expected 3.10${NC}"
    fi
else
    echo -e "${RED}Error: python3 not found${NC}"
    exit 1
fi

# Check for required files
echo -e "\n${BLUE}Checking required files...${NC}"

# Exercise 00
check_directory "ex00"
if [ $? -eq 0 ]; then
    if [ -f "ex00/give_bmi.py" ]; then
        echo -e "${GREEN}✓ ex00/give_bmi.py found${NC}"
    else
        echo -e "${RED}✗ ex00/give_bmi.py not found${NC}"
    fi
fi

# Exercise 01
check_directory "ex01"
if [ $? -eq 0 ]; then
    if [ -f "ex01/array2D.py" ]; then
        echo -e "${GREEN}✓ ex01/array2D.py found${NC}"
    else
        echo -e "${RED}✗ ex01/array2D.py not found${NC}"
    fi
fi

# Exercise 02
check_directory "ex02"
if [ $? -eq 0 ]; then
    if [ -f "ex02/load_image.py" ]; then
        echo -e "${GREEN}✓ ex02/load_image.py found${NC}"
    else
        echo -e "${RED}✗ ex02/load_image.py not found${NC}"
    fi
    check_image "ex02/landscape.jpg"
fi

# Exercise 03
check_directory "ex03"
if [ $? -eq 0 ]; then
    if [ -f "ex03/load_image.py" ] && [ -f "ex03/zoom.py" ]; then
        echo -e "${GREEN}✓ ex03/load_image.py and zoom.py found${NC}"
    else
        echo -e "${RED}✗ ex03/load_image.py or zoom.py not found${NC}"
    fi
    check_image "ex03/animal.jpeg"
fi

# Exercise 04
check_directory "ex04"
if [ $? -eq 0 ]; then
    if [ -f "ex04/load_image.py" ] && [ -f "ex04/rotate.py" ]; then
        echo -e "${GREEN}✓ ex04/load_image.py and rotate.py found${NC}"
    else
        echo -e "${RED}✗ ex04/load_image.py or rotate.py not found${NC}"
    fi
    check_image "ex04/animal.jpeg"
fi

# Exercise 05
check_directory "ex05"
if [ $? -eq 0 ]; then
    if [ -f "ex05/load_image.py" ] && [ -f "ex05/pimp_image.py" ]; then
        echo -e "${GREEN}✓ ex05/load_image.py and pimp_image.py found${NC}"
    else
        echo -e "${RED}✗ ex05/load_image.py or pimp_image.py not found${NC}"
    fi
    check_image "ex05/landscape.jpg"
fi

# Run actual tests
echo -e "\n${BLUE}Running tests...${NC}\n"

# Exercise 00
run_test "Exercise 00" \
    "cd ex00 && python3 tester.py 2>&1" \
    "BMI Calculator"

# Exercise 01
run_test "Exercise 01" \
    "cd ex01 && python3 test_array2D.py 2>&1" \
    "2D Array Slicing"

# Exercise 02
run_test "Exercise 02" \
    "cd ex02 && python3 tester.py 2>&1" \
    "Load Image"

# Exercise 03
run_test "Exercise 03" \
    "cd ex03 && python3 zoom.py 2>&1" \
    "Zoom Image (requires manual verification)"

# Exercise 04
run_test "Exercise 04" \
    "cd ex04 && python3 rotate.py 2>&1" \
    "Rotate Image (requires manual verification)"

# Exercise 05
run_test "Exercise 05" \
    "cd ex05 && python3 tester.py 2>&1" \
    "Pimp Image Filters"

# Summary
echo -e "${BLUE}${SEPARATOR}${NC}"
echo -e "${BLUE}Test Summary${NC}"
echo -e "${BLUE}${SEPARATOR}${NC}"
echo -e "Total tests: $TOTAL"
echo -e "${GREEN}Passed: $PASSED${NC}"
echo -e "${RED}Failed: $FAILED${NC}"

if [ $FAILED -eq 0 ]; then
    echo -e "\n${GREEN}🎉 All tests passed!${NC}"
    exit 0
else
    echo -e "\n${RED}❌ Some tests failed. Check the output above.${NC}"
    exit 1
fi
