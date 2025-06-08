import os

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

    # 3. 执行测试并生成原始报告数据
    pytest_args = [
        "--alluredir", results_dir,  # 指定结果目录
        "-v",  # 详细输出
        "--clean-alluredir"  # 清理历史结果
    ]
    pytest.main(pytest_args)

    # 4. 生成HTML报告（两种方式任选其一）

    # 方式1：直接打开网页报告（推荐）
    subprocess.call(f"allure serve {results_dir} --lang zh", shell=True, env=os.environ)

    # 方式2：生成静态HTML报告
    # subprocess.call(f"allure generate {results_dir} -o {report_dir} --clean --lang zh", shell=True)
    # print(f"报告已生成至: {os.path.abspath(report_dir)}/index.html")
#     allure generate ./test-results -o test-report --lang zh


if __name__ == "__main__":
    run_tests()
