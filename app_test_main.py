import os
import sys

import pytest
import subprocess

def run_tests():
    # 1. 定义报告路径
    results_dir = "./test-results"
    report_dir = "./test-report"
    # 2. 清理历史结果（可选）
    if os.path.exists(results_dir):
        for file in os.listdir(results_dir):
            os.remove(os.path.join(results_dir, file))

    # 3. 按照指定顺序执行测试用例
    test_order = [
        "test_case/test_loan.py",
        "test_case/test_login_out.py",
        "test_case/test_pay.py",
        "test_case/test_login_out.py",
        "test_case/test_login_otp.py",
        "test_case/test_login_out.py",
        "test_case/test_login_password.py",
        "test_case/test_login_out.py",
        "test_case/test_app_start.py",
        "test_case/test_coupon.py",
        "test_case/test_homeresource_click.py",
        "test_case/test_living_payment.py",
        "test_case/test_page_scroll.py",
        "test_case/test_tab_switch.py",
        "test_case/test_h5_card.py",
    ]
    
    # 执行所有测试用例
    for test_file in test_order:
        print(f"正在执行测试用例: {test_file}")
        pytest_args = [
            test_file,
            "--alluredir", results_dir,  # 指定结果目录
            "-v",  # 详细输出
            "--clean-alluredir"  # 清理历史结果
        ]
        exit_code = pytest.main(pytest_args)
        if exit_code != 0:
            print(f"测试用例 {test_file} 执行失败，退出码: {exit_code}")

    # 4. 生成HTML报告（两种方式任选其一）

    # 方式1：直接打开网页报告（推荐）
    subprocess.call(f"allure serve {results_dir} --lang zh", shell=True, env=os.environ)

    # 方式2：生成静态HTML报告
    # subprocess.call(f"allure generate {results_dir} -o {report_dir} --clean --lang zh", shell=True)
    # print(f"报告已生成至: {os.path.abspath(report_dir)}/index.html")
#     allure generate ./test-results -o test-report --lang zh


if __name__ == "__main__":
    run_tests()
