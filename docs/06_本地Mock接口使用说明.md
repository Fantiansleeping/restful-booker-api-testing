# 本地 Mock 接口使用说明

## 为什么加这个

Restful Booker 是公开练习接口，但有时会因为网络、线路或服务状态访问不稳定。

为了保证你随时能练接口测试，这里提供了一个本地 Mock 接口服务。

它支持：

- `GET /ping`
- `POST /auth`
- `GET /booking`
- `POST /booking`
- `GET /booking/{booking_id}`
- `PUT /booking/{booking_id}`
- `PATCH /booking/{booking_id}`
- `DELETE /booking/{booking_id}`

## 启动方式

打开 PowerShell：

```powershell
cd D:\Codex_document\RestfulBooker接口测试项目\mock_api
py simple_booking_api.py
```

看到下面内容说明启动成功：

```text
Local booking API running at http://127.0.0.1:8000
```

## Postman 环境变量

如果使用本地 Mock 服务，把 `base_url` 改成：

```text
http://127.0.0.1:8000
```

其他变量不变：

```text
token =
booking_id =
```

## 登录账号

```text
username = admin
password = password123
```

获取到的 token：

```text
local-demo-token
```

## 注意

这个 Mock 服务的数据存在内存里，关闭服务后，新建的数据会消失。

这不影响练习接口测试，反而更适合你反复练创建、修改、删除流程。

