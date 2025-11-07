package com.inspect.controller;

import com.inspect.common.Result;
import com.inspect.model.Device;
import com.inspect.service.DeviceService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/device")
public class DeviceController {
    @Autowired
    private DeviceService deviceService;

    // 添加设备：返回Result<Object>（匹配success(String msg)）
    @PostMapping
    public Result<Object> addDevice(@RequestBody Device device) {
        try {
            deviceService.addDevice(device);
            return Result.success("设备添加成功"); // 对应Result<Object>
        } catch (Exception e) {
            return Result.error("添加失败：" + e.getMessage()); // 对应Result<Object>
        }
    }

    // 获取设备列表：返回Result<List<Device>>（匹配success(T data)）
    @GetMapping
    public Result<List<Device>> getDevices() {
        List<Device> devices = deviceService.findAll();
        return Result.success(devices); // 编译器自动推断T=List<Device>
    }

    // 获取单设备：返回Result<Device>（匹配success(T data)）
    @GetMapping("/{id}")
    public Result<Device> getDevice(@PathVariable Integer id) {
        Device device = deviceService.findById(id);
        if (device == null) {
            return Result.error("设备不存在", null); // 调用重载的error方法
        }
        return Result.success(device);
    }

    // 更新状态：返回Result<Object>
    @PutMapping("/{id}/status")
    public Result<Object> updateStatus(@PathVariable Integer id, @RequestParam String status) {
        deviceService.updateStatus(id, status);
        return Result.success("状态更新成功");
    }
}
