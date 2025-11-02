#!/usr/bin/env python3
"""
ToolHub AI Backend Comprehensive Test Suite
Tests all backend APIs and tool functionality
"""

import requests
import json
import base64
import sys
import os
from datetime import datetime

# Get backend URL from frontend .env
def get_backend_url():
    try:
        with open('/app/frontend/.env', 'r') as f:
            for line in f:
                if line.startswith('REACT_APP_BACKEND_URL='):
                    return line.split('=', 1)[1].strip()
    except:
        pass
    return "http://localhost:8001"

BASE_URL = get_backend_url() + "/api"
print(f"Testing backend at: {BASE_URL}")

class ToolHubTester:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "errors": []
        }
    
    def log_result(self, test_name, success, message="", response_data=None):
        """Log test result"""
        self.results["total_tests"] += 1
        if success:
            self.results["passed"] += 1
            print(f"✅ {test_name}: {message}")
        else:
            self.results["failed"] += 1
            error_msg = f"❌ {test_name}: {message}"
            if response_data:
                error_msg += f" | Response: {response_data}"
            print(error_msg)
            self.results["errors"].append(error_msg)
    
    def test_health_check(self):
        """Test basic health endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/health")
            if response.status_code == 200:
                self.log_result("Health Check", True, "API is healthy")
                return True
            else:
                self.log_result("Health Check", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_result("Health Check", False, f"Connection error: {str(e)}")
            return False
    
    def test_tool_registry(self):
        """Test tool registry - should return 107 tools"""
        try:
            response = self.session.get(f"{self.base_url}/tools/list")
            if response.status_code == 200:
                data = response.json()
                tools = data.get("tools", [])
                total = data.get("total", 0)
                
                if total == 107:
                    self.log_result("Tool Registry Count", True, f"Found {total} tools as expected")
                else:
                    self.log_result("Tool Registry Count", False, f"Expected 107 tools, got {total}")
                
                # Check if tools have required fields
                if tools and len(tools) > 0:
                    sample_tool = tools[0]
                    required_fields = ["id", "name", "credits", "public", "has_access"]
                    missing_fields = [field for field in required_fields if field not in sample_tool]
                    
                    if not missing_fields:
                        self.log_result("Tool Registry Structure", True, "Tools have correct structure")
                    else:
                        self.log_result("Tool Registry Structure", False, f"Missing fields: {missing_fields}")
                
                return total == 107
            else:
                self.log_result("Tool Registry", False, f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_result("Tool Registry", False, f"Error: {str(e)}")
            return False
    
    def test_financial_calculator(self):
        """Test mortgage calculator"""
        try:
            # Test mortgage calculator with specified params
            form_data = {
                'principal': '300000',
                'annual_rate': '5',
                'years': '30'
            }
            
            response = self.session.post(f"{self.base_url}/tools/mortgage_calculator/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                # Check if result has expected fields
                expected_fields = ["monthly_payment", "total_payment", "total_interest", "principal", "annual_rate"]
                missing_fields = [field for field in expected_fields if field not in data]
                
                if not missing_fields:
                    monthly_payment = data.get("monthly_payment", 0)
                    # Rough validation - mortgage payment should be reasonable
                    if 1000 < monthly_payment < 2000:
                        self.log_result("Financial Calculator (Mortgage)", True, 
                                      f"Monthly payment: ${monthly_payment}")
                    else:
                        self.log_result("Financial Calculator (Mortgage)", False, 
                                      f"Unexpected monthly payment: ${monthly_payment}")
                else:
                    self.log_result("Financial Calculator (Mortgage)", False, 
                                  f"Missing fields: {missing_fields}")
                
                return True
            else:
                self.log_result("Financial Calculator (Mortgage)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Financial Calculator (Mortgage)", False, f"Error: {str(e)}")
            return False
    
    def test_health_calculator(self):
        """Test BMI calculator"""
        try:
            form_data = {
                'weight': '70',
                'height': '175',
                'age': '30',
                'gender': 'male'
            }
            
            response = self.session.post(f"{self.base_url}/tools/bmi_calculator/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                # BMI calculator should return BMI value
                result = data.get("result", {})
                if "bmi" in result or "bmr" in result or "bmi" in data or "bmr" in data:
                    bmi_value = result.get("bmi") or result.get("bmr") or data.get("bmi") or data.get("bmr", 0)
                    if 15 < bmi_value < 35:  # Reasonable BMI/BMR range
                        self.log_result("Health Calculator (BMI)", True, f"BMI/BMR: {bmi_value}")
                    else:
                        self.log_result("Health Calculator (BMI)", False, f"Unexpected BMI/BMR: {bmi_value}")
                else:
                    self.log_result("Health Calculator (BMI)", False, f"No BMI/BMR in response: {data}")
                
                return True
            else:
                self.log_result("Health Calculator (BMI)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Health Calculator (BMI)", False, f"Error: {str(e)}")
            return False
    
    def test_academic_calculator(self):
        """Test GPA calculator"""
        try:
            # Test with JSON data for grades
            form_data = {
                'grades': json.dumps([
                    {"grade": "A", "credits": 3},
                    {"grade": "B", "credits": 4}
                ]),
                'scale': '4.0'
            }
            
            response = self.session.post(f"{self.base_url}/tools/gpa_calculator/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                if "gpa" in data:
                    gpa = data.get("gpa", 0)
                    if 2.0 <= gpa <= 4.0:  # Reasonable GPA range
                        self.log_result("Academic Calculator (GPA)", True, f"GPA: {gpa}")
                    else:
                        self.log_result("Academic Calculator (GPA)", False, f"Unexpected GPA: {gpa}, Full response: {data}")
                else:
                    self.log_result("Academic Calculator (GPA)", False, f"No GPA in response: {data}")
                
                return True
            else:
                self.log_result("Academic Calculator (GPA)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Academic Calculator (GPA)", False, f"Error: {str(e)}")
            return False
    
    def test_engineering_calculator(self):
        """Test electrical resistance calculator"""
        try:
            form_data = {
                'resistances': json.dumps([10, 20, 30]),
                'connection': 'series'
            }
            
            response = self.session.post(f"{self.base_url}/tools/electrical_resistance/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                if "total_resistance" in data:
                    total_resistance = data.get("total_resistance", 0)
                    # For series: 10 + 20 + 30 = 60 ohms
                    if total_resistance == 60:
                        self.log_result("Engineering Calculator (Resistance)", True, 
                                      f"Total resistance: {total_resistance} ohms")
                    else:
                        self.log_result("Engineering Calculator (Resistance)", False, 
                                      f"Expected 60 ohms, got {total_resistance}")
                else:
                    self.log_result("Engineering Calculator (Resistance)", False, 
                                  f"No total_resistance in response: {data}")
                
                return True
            else:
                self.log_result("Engineering Calculator (Resistance)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Engineering Calculator (Resistance)", False, f"Error: {str(e)}")
            return False
    
    def test_chemistry_calculator(self):
        """Test molecular weight calculator"""
        try:
            form_data = {
                'formula': 'H2O'
            }
            
            response = self.session.post(f"{self.base_url}/tools/molecular_weight/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                if "molecular_weight" in data:
                    molecular_weight = data.get("molecular_weight", 0)
                    # H2O should be approximately 18.015 g/mol
                    if 17.5 <= molecular_weight <= 18.5:
                        self.log_result("Chemistry Calculator (Molecular Weight)", True, 
                                      f"H2O molecular weight: {molecular_weight} g/mol")
                    else:
                        self.log_result("Chemistry Calculator (Molecular Weight)", False, 
                                      f"Expected ~18 g/mol, got {molecular_weight}")
                else:
                    self.log_result("Chemistry Calculator (Molecular Weight)", False, 
                                  f"No molecular_weight in response: {data}")
                
                return True
            else:
                self.log_result("Chemistry Calculator (Molecular Weight)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Chemistry Calculator (Molecular Weight)", False, f"Error: {str(e)}")
            return False
    
    def test_universal_converter(self):
        """Test universal file converter (MOCK)"""
        try:
            # Create a simple test file (base64 encoded text)
            test_content = "Hello, World!"
            test_file_b64 = base64.b64encode(test_content.encode()).decode()
            
            form_data = {
                'file_data': test_file_b64,
                'filename': 'test.txt',
                'target_format': 'pdf'
            }
            
            response = self.session.post(f"{self.base_url}/tools/universal_converter/execute", data=form_data)
            
            if response.status_code == 200:
                data = response.json()
                
                # Check if it's in mock mode and has expected fields
                expected_fields = ["success", "mock_mode", "source_format", "target_format"]
                missing_fields = [field for field in expected_fields if field not in data]
                
                if not missing_fields and data.get("mock_mode") == True:
                    self.log_result("Universal Converter (MOCK)", True, 
                                  f"Mock conversion from {data.get('source_format')} to {data.get('target_format')}")
                else:
                    self.log_result("Universal Converter (MOCK)", False, 
                                  f"Missing fields or not in mock mode: {data}")
                
                return True
            else:
                self.log_result("Universal Converter (MOCK)", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Universal Converter (MOCK)", False, f"Error: {str(e)}")
            return False
    
    def test_admin_pricing_tools(self):
        """Test admin pricing tools API"""
        try:
            response = self.session.get(f"{self.base_url}/admin/pricing/tools")
            
            if response.status_code == 200:
                data = response.json()
                
                if "tools" in data and "total" in data:
                    tools = data.get("tools", [])
                    total = data.get("total", 0)
                    
                    if total > 0 and len(tools) > 0:
                        # Check structure of first tool
                        sample_tool = tools[0]
                        expected_fields = ["tool_id", "tool_name", "credits", "enabled"]
                        missing_fields = [field for field in expected_fields if field not in sample_tool]
                        
                        if not missing_fields:
                            self.log_result("Admin Pricing Tools", True, 
                                          f"Found {total} tools with correct structure")
                        else:
                            self.log_result("Admin Pricing Tools", False, 
                                          f"Missing fields in tool structure: {missing_fields}")
                    else:
                        self.log_result("Admin Pricing Tools", False, "No tools found in response")
                else:
                    self.log_result("Admin Pricing Tools", False, "Missing 'tools' or 'total' in response")
                
                return True
            elif response.status_code == 401:
                self.log_result("Admin Pricing Tools", True, "Authentication required (expected for admin endpoint)")
                return True
            else:
                self.log_result("Admin Pricing Tools", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Admin Pricing Tools", False, f"Error: {str(e)}")
            return False
    
    def test_admin_pricing_plans(self):
        """Test admin pricing plans API"""
        try:
            response = self.session.get(f"{self.base_url}/admin/pricing/plans")
            
            if response.status_code == 200:
                data = response.json()
                
                if "plans" in data:
                    plans = data.get("plans", [])
                    
                    if len(plans) > 0:
                        # Check structure of first plan
                        sample_plan = plans[0]
                        expected_fields = ["id", "name", "price", "features"]
                        missing_fields = [field for field in expected_fields if field not in sample_plan]
                        
                        if not missing_fields:
                            self.log_result("Admin Pricing Plans", True, 
                                          f"Found {len(plans)} plans with correct structure")
                        else:
                            self.log_result("Admin Pricing Plans", False, 
                                          f"Missing fields in plan structure: {missing_fields}")
                    else:
                        self.log_result("Admin Pricing Plans", False, "No plans found in response")
                else:
                    self.log_result("Admin Pricing Plans", False, "Missing 'plans' in response")
                
                return True
            elif response.status_code == 401:
                self.log_result("Admin Pricing Plans", True, "Authentication required (expected for admin endpoint)")
                return True
            else:
                self.log_result("Admin Pricing Plans", False, 
                              f"Status: {response.status_code}, Response: {response.text}")
                return False
        except Exception as e:
            self.log_result("Admin Pricing Plans", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all backend tests"""
        print("=" * 60)
        print("ToolHub AI Backend Comprehensive Test Suite")
        print("=" * 60)
        print(f"Testing backend at: {self.base_url}")
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        # Test basic connectivity first
        if not self.test_health_check():
            print("❌ Backend is not accessible. Stopping tests.")
            return self.results
        
        # Core functionality tests
        print("\n🔧 Testing Core Functionality:")
        self.test_tool_registry()
        
        # Calculator tests
        print("\n🧮 Testing Calculator Tools:")
        self.test_financial_calculator()
        self.test_health_calculator()
        self.test_academic_calculator()
        self.test_engineering_calculator()
        self.test_chemistry_calculator()
        
        # File converter test
        print("\n📁 Testing File Converter:")
        self.test_universal_converter()
        
        # Admin API tests
        print("\n👑 Testing Admin APIs:")
        self.test_admin_pricing_tools()
        self.test_admin_pricing_plans()
        
        # Summary
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.results['total_tests']}")
        print(f"Passed: {self.results['passed']} ✅")
        print(f"Failed: {self.results['failed']} ❌")
        
        if self.results['failed'] > 0:
            print(f"\nFailed Tests:")
            for error in self.results['errors']:
                print(f"  • {error}")
        
        success_rate = (self.results['passed'] / self.results['total_tests']) * 100 if self.results['total_tests'] > 0 else 0
        print(f"\nSuccess Rate: {success_rate:.1f}%")
        
        return self.results

if __name__ == "__main__":
    tester = ToolHubTester()
    results = tester.run_all_tests()
    
    # Exit with appropriate code
    sys.exit(0 if results['failed'] == 0 else 1)