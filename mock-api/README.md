# 本地 Mock API

## 作用

公开 Restful Booker 接口有时会因为网络或服务状态访问不稳定。为了保证接口测试练习可以稳定进行，本项目提供了一个本地 Mock API 服务。

## 启动方式

在当前目录打开 PowerShell：

```powershell
py simple_booking_api.py
```

启动成功后：

```text
Local booking API running at http://127.0.0.1:8000
Press Ctrl+C to stop.
```

## 支持接口

| 请求方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/ping` | 健康检查 |
| POST | `/auth` | 获取 token |
| GET | `/booking` | 查询订单 ID 列表 |
| POST | `/booking` | 创建订单 |
| GET | `/booking/{booking_id}` | 查询订单详情 |
| PUT | `/booking/{booking_id}` | 完整修改订单 |
| PATCH | `/booking/{booking_id}` | 部分修改订单 |
| DELETE | `/booking/{booking_id}` | 删除订单 |

## 登录数据

```text
username = admin
password = password123
```

返回 token：

```text
local-demo-token
```

## 注意

数据存储在内存中，服务关闭后新建订单会丢失。该设计适合练习接口测试流程，不用于生产环境。

