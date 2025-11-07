package com.inspect.service;

import com.inspect.model.Device;
import com.inspect.repository.DeviceRepository;
import com.inspect.util.EncryptionUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class DeviceService {
    @Autowired
    private DeviceRepository deviceRepo;
    @Autowired
    private EncryptionUtil encryptionUtil;

    // 添加设备（加密密码）
    public void addDevice(Device device) {
        // 加密密码后存储
        String encryptedPwd = encryptionUtil.encrypt(device.getPasswordEnc());
        device.setPasswordEnc(encryptedPwd);
        deviceRepo.save(device);
    }

    // 查询所有设备
    public List<Device> findAll() {
        return deviceRepo.findAll();
    }

    // 查询单设备
    public Device findById(Integer id) {
        return deviceRepo.findById(id).orElse(null);
    }

    // 更新设备状态
    public void updateStatus(Integer id, String status) {
        Device device = findById(id);
        if (device != null) {
            device.setStatus(status);
            deviceRepo.save(device);
        }
    }

    // 获取解密后的密码（供采集服务调用）
    public String getDecryptedPassword(Integer deviceId) {
        Device device = findById(deviceId);
        return device != null ? encryptionUtil.decrypt(device.getPasswordEnc()) : null;
    }
}
