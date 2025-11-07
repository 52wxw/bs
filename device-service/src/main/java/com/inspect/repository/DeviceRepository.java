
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

    // 添加设备（密码加密）
    @PostMapping
    public Result addDevice(@RequestBody Device device) {
        try {
            deviceService.addDevice(device);
            return Result.success("设备添加成功");
        } catch (Exception e) {
            return Result.error("添加失败：" + e.getMessage());
        }
    }

    // 获取设备列表
    @GetMapping
    public Result<List<Device>> getDevices() {
        return Result.success(deviceService.findAll());
    }

    // 获取单设备详情
    @GetMapping("/{id}")
    public Result<Device> getDevice(@PathVariable Integer id) {
        Device device = deviceService.findById(id);
        if (device == null) {
            return Result.error("设备不存在");
        }
        return Result.success(device);
    }

    // 更新设备状态（在线/离线）
    @PutMapping("/{id}/status")
    public Result updateStatus(@PathVariable Integer id, @RequestParam String status) {
        deviceService.updateStatus(id, status);
        return Result.success("状态更新成功");
    }
}
