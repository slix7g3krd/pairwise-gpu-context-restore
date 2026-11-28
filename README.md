# pairwise-gpu-context-restore

## 领域

游戏、图形与多媒体

## 主题

GPU 上下文丢失后的资源重建与帧恢复

## 说明

上下文代际、资源重建注册表、着色器重编译。

初始状态下 `graphics/gpucontext.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
