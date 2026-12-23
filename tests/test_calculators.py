import importlib.util
from pathlib import Path
import unittest
import subprocess
import sys
import json

ROOT=Path(__file__).resolve().parents[1]

def load(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

FIN=ROOT/'skills/mj-financial-intelligence/scripts/finance_metrics.py'
GROW=ROOT/'skills/mj-lean-startup/scripts/growth_metrics.py'
finance=load('finance_metrics',FIN); growth=load('growth_metrics',GROW)

class FinanceTests(unittest.TestCase):
    def test_source_capital_example(self):
        r=finance.calculate({'operation':'capital','cash_flows':[-3000,1310,1310,1310],'discount_rate':.09})
        self.assertAlmostEqual(r['npv'],315.996012444509,places=7)
        self.assertAlmostEqual(r['irr'],.14819520705149,places=9)
        self.assertAlmostEqual(r['profitability_index'],1.105332004148,places=9)
        self.assertEqual(r['payback_end_period'],3)
    def test_first_source_example(self):
        r=finance.capital({'cash_flows':[-3000,1300,1300,1300],'discount_rate':.08})
        self.assertAlmostEqual(r['npv'],350.22608342224,places=7)
        self.assertAlmostEqual(r['irr'],.14359667846177,places=9)
    def test_negative_irr(self):
        r=finance.capital({'cash_flows':[-100,80],'discount_rate':0})
        self.assertAlmostEqual(r['irr'],-.2,places=9)
        self.assertIsNone(r['payback_end_period'])
    def test_nonconventional_irr_not_forced(self):
        r=finance.capital({'cash_flows':[-100,230,-132],'discount_rate':.1})
        self.assertIsNone(r['irr'])
    def test_working_capital_different_flow_bases(self):
        r=finance.working_capital({'period_days':360,'receivables_basis':200,'inventory_basis':300,'payables_basis':120,'credit_sales_or_proxy':3600,'cogs':2160,'credit_purchases_or_proxy':1440,'current_assets':800,'current_liabilities':500})
        self.assertEqual(r['dso'],20);self.assertEqual(r['dii'],50);self.assertEqual(r['dpo'],30)
        self.assertEqual(r['cash_conversion_days'],40);self.assertEqual(r['receivables_inventory_minus_payables'],380);self.assertEqual(r['total_working_capital'],300)
        self.assertEqual(r['cash_per_day_dpo_increase'],4)
    def test_zero_denominators_and_missing_inputs(self):
        r=finance.ratios({'gross_profit':50,'revenue':0})
        self.assertIsNone(r['ratios']['gross_margin']);self.assertIn('roa',r['missing_inputs'])
    def test_bad_discount_rate(self):
        with self.assertRaises(ValueError): finance.capital({'cash_flows':[-100,200],'discount_rate':-1})
    def test_cli_success_and_error(self):
        good=subprocess.run([sys.executable,str(FIN)],input='{"operation":"capital","cash_flows":[-100,110],"discount_rate":0.1}',text=True,capture_output=True)
        self.assertEqual(good.returncode,0);self.assertAlmostEqual(json.loads(good.stdout)['npv'],0)
        bad=subprocess.run([sys.executable,str(FIN)],input='{"operation":"capital","cash_flows":[-1,true],"discount_rate":0.1}',text=True,capture_output=True)
        self.assertEqual(bad.returncode,2)

class GrowthTests(unittest.TestCase):
    def test_sticky(self):
        r=growth.calculate({'engine':'sticky','starting_customers':100,'new_customers':20,'lost_starting_customers':8})
        self.assertAlmostEqual(r['net_change_on_starting_base'],.12);self.assertAlmostEqual(r['retention_rate'],.92);self.assertEqual(r['ending_customers_if_no_new_customer_churn'],112)
    def test_sticky_invalid(self):
        with self.assertRaises(ValueError): growth.calculate({'engine':'sticky','starting_customers':5,'new_customers':0,'lost_starting_customers':6})
    def test_viral(self):
        self.assertEqual(growth.calculate({'engine':'viral','eligible_referrers':100,'attributable_activated_referrals':45})['activated_referrals_per_referrer'],.45)
    def test_paid(self):
        r=growth.calculate({'engine':'paid','attributable_acquisition_cost':3500,'acquired_customers':50,'estimated_lifetime_contribution_per_customer':120})
        self.assertEqual(r['acquisition_cost_per_customer'],70);self.assertEqual(r['lifetime_contribution_minus_acquisition_cost'],50)
    def test_zero_users(self):
        r=growth.calculate({'engine':'viral','eligible_referrers':0,'attributable_activated_referrals':0})
        self.assertIsNone(r['activated_referrals_per_referrer'])
    def test_cli_invalid(self):
        r=subprocess.run([sys.executable,str(GROW)],input='{"engine":"viral","eligible_referrers":-1,"attributable_activated_referrals":3}',text=True,capture_output=True)
        self.assertEqual(r.returncode,2)

if __name__=='__main__': unittest.main()
