# Restful Booker 接口清单

## 1. 健康检查

- 接口名称：Ping
- 请求方法：GET
- 请求路径：`/ping`
- 预期状态码：201
- 作用：判断服务是否可用

## 2. 获取 Token

- 接口名称：Create Token
- 请求方法：POST
- 请求路径：`/auth`
- 请求头：`Content-Type: application/json`
- 请求体：

```json
{
  "username": "admin",
  "password": "password123"
}
```

- 预期状态码：200
- 预期响应：返回 `token`

## 3. 查询订单列表

- 接口名称：Get Booking IDs
- 请求方法：GET
- 请求路径：`/booking`
- 预期状态码：200
- 预期响应：返回 bookingid 列表

## 4. 查询单个订单

- 接口名称：Get Booking
- 请求方法：GET
- 请求路径：`/booking/{booking_id}`
- 请求头：`Accept: application/json`
- 预期状态码：200
- 预期响应：返回订单详情

## 5. 创建订单

- 接口名称：Create Booking
- 请求方法：POST
- 请求路径：`/booking`
- 请求头：
  - `Content-Type: application/json`
  - `Accept: application/json`
- 请求体：

```json
{
  "firstname": "FantianSleeping",
  "lastname": "DemoUser",
  "totalprice": 199,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2026-06-01",
    "checkout": "2026-06-05"
  },
  "additionalneeds": "Breakfast"
}
```

- 预期状态码：200
- 预期响应：返回 `bookingid` 和订单详情

## 6. 完整修改订单

- 接口名称：Update Booking
- 请求方法：PUT
- 请求路径：`/booking/{booking_id}`
- 请求头：
  - `Content-Type: application/json`
  - `Accept: application/json`
  - `Cookie: token={{token}}`
- 预期状态码：200
- 预期响应：返回修改后的订单详情

## 7. 部分修改订单

- 接口名称：Partial Update Booking
- 请求方法：PATCH
- 请求路径：`/booking/{booking_id}`
- 请求头：
  - `Content-Type: application/json`
  - `Accept: application/json`
  - `Cookie: token={{token}}`
- 预期状态码：200
- 预期响应：返回修改后的订单详情

## 8. 删除订单

- 接口名称：Delete Booking
- 请求方法：DELETE
- 请求路径：`/booking/{booking_id}`
- 请求头：`Cookie: token={{token}}`
- 预期状态码：201
- 作用：删除指定订单
