-- 设备表
CREATE TABLE IF NOT EXISTS `device` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '设备ID',
  `name` varchar(50) NOT NULL COMMENT '设备名称',
  `ip` varchar(20) NOT NULL UNIQUE COMMENT '管理IP',
  `vendor` varchar(20) NOT NULL COMMENT '厂商（华为/思科/H3C）',
  `model` varchar(30) NOT NULL COMMENT '设备型号',
  `protocol` varchar(10) DEFAULT 'ssh' COMMENT '采集协议',
  `username` varchar(50) NOT NULL COMMENT '登录用户名',
  `password_enc` varchar(100) NOT NULL COMMENT '加密后的密码',
  `status` varchar(10) DEFAULT 'offline' COMMENT '在线状态',
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 巡检报告表
CREATE TABLE IF NOT EXISTS `inspect_report` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '报告ID',
  `device_id` int(11) NOT NULL COMMENT '设备ID',
  `inspect_time` datetime NOT NULL COMMENT '巡检时间',
  `health_score` int(3) NOT NULL COMMENT '健康评分(0-100)',
  `abnormal` text COMMENT '异常信息',
  `repair_result` text COMMENT '修复结果',
  `log_hash` varchar(64) COMMENT '区块链存证哈希',
  PRIMARY KEY (`id`),
  FOREIGN KEY (`device_id`) REFERENCES `device`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 操作日志表（审计用）
CREATE TABLE IF NOT EXISTS `operation_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '日志ID',
  `user_id` int(11) NOT NULL COMMENT '操作用户ID',
  `device_id` int(11) NOT NULL COMMENT '设备ID',
  `op_type` varchar(20) NOT NULL COMMENT '操作类型',
  `op_content` text COMMENT '操作内容',
  `op_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '操作时间',
  `result` varchar(10) DEFAULT 'success' COMMENT '操作结果',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 初始化测试数据（eNSP虚拟设备）
INSERT INTO `device` (`name`, `ip`, `vendor`, `model`, `username`, `password_enc`)
VALUES 
('华为AR1000路由器', '192.168.31.100', '华为', 'AR1000', 'admin', 'gAAAAABk...'), -- 替换为实际加密后的密码
('思科2800路由器', '192.168.31.101', '思科', '2800', 'cisco', 'gAAAAABk...');
