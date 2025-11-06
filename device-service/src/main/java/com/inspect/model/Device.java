package com.inspect.model;

import javax.persistence.*;
import lombok.Data;

@Entity
@Table(name = "device")
@Data
public class Device {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;
    private String name;
    private String ip;
    private String vendor; // 华为/思科/H3C
    private String model;  // AR1000/S5700等
    private String protocol; // ssh/snmp
    private String username;
    @Column(name = "password_enc") // AES加密存储
    private String passwordEnc;
    private String status; // online/offline
}
