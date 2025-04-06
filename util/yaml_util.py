from pathlib import Path

import yaml


def read_yaml(path):
    yaml_file_path = f'{get_project_root()}/{path}'
    print(yaml_file_path)
    with open(yaml_file_path, encoding="utf-8") as f:
        yaml_data = yaml.safe_load(f)
        return yaml_data


def get_project_root():
    # 获取当前文件的路径
    current_file = Path(__file__).resolve()
    # 获取当前文件所在目录
    current_dir = current_file.parent
    # 获取项目根目录（假设项目根目录是当前文件的父级目录）
    project_root = current_dir.parent
    return project_root


if __name__ == '__main__':
    print(read_yaml('test_case.yaml')['user']['password'])
