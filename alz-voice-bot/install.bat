@echo off
echo === 升级 pip/setuptools/wheel，确保兼容性 ===
python -m pip install --upgrade pip setuptools wheel -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn

echo === 安装 openai, gradio, langgraph (清华源) ===
pip install openai gradio langgraph -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn

echo === 测试导入 ===
python - <<EOF
import openai, gradio, langgraph
print("✅ openai, gradio, langgraph 已成功导入！")
EOF

pause
