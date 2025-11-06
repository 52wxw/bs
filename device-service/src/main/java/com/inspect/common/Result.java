package com.inspect.common;

import lombok.Data;

/**
 * 接口统一返回格式
 */
@Data
public class Result<T> {
    private int code;       // 响应码（200成功，500失败）
    private String msg;     // 响应信息
    private T data;         // 响应数据

    // 成功响应（无数据）
    public static <T> Result<T> success(String msg) {
        return new Result<>(200, msg, null);
    }

    // 成功响应（带数据）
    public static <T> Result<T> success(T data) {
        return new Result<>(200, "操作成功", data);
    }

    // 失败响应
    public static <T> Result<T> error(String msg) {
        return new Result<>(500, msg, null);
    }
}
