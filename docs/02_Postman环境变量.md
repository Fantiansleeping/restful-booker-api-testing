# Postman 环境变量配置

## 需要创建的环境变量

建议创建一个环境，名称：

```text
Restful Booker Dev
```

变量：

```text
base_url = https://restful-booker.herokuapp.com
token =
booking_id =
```

## 使用方法

请求地址统一写成：

```text
{{base_url}}/booking
```

获取 Token 后，把响应里的 `token` 保存到环境变量 `token`。

创建订单后，把响应里的 `bookingid` 保存到环境变量 `booking_id`。

## Postman Tests 示例

### 判断状态码

```javascript
pm.test("Status code is 200", function () {
  pm.response.to.have.status(200);
});
```

### 判断返回 token

```javascript
pm.test("Response has token", function () {
  const data = pm.response.json();
  pm.expect(data.token).to.exist;
});
```

### 保存 token

```javascript
const data = pm.response.json();
pm.environment.set("token", data.token);
```

### 保存 booking_id

```javascript
const data = pm.response.json();
pm.environment.set("booking_id", data.bookingid);
```

