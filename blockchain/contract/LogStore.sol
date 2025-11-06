// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * 网络运维日志存证合约
 * 功能：存储巡检/修复操作日志哈希，确保不可篡改、可追溯
 */
contract LogStore {
    // 日志结构体（仅存关键信息，完整数据存MySQL）
    struct OperationLog {
        string deviceId;    // 设备ID
        string opType;      // 操作类型：inspect/repair
        string logHash;     // 日志内容哈希
        uint256 timestamp;  // 操作时间戳
        string operator;    // 操作用户
    }

    OperationLog[] public logs;  // 日志列表
    mapping(string => uint256[]) public deviceLogIds;  // 设备ID -> 日志ID列表

    // 事件：日志上链通知
    event LogUploaded(uint256 logId, string deviceId, string opType, uint256 timestamp);

    /**
     * 上传日志存证
     * @param deviceId 设备ID
     * @param opType 操作类型
     * @param logHash 日志内容SHA256哈希
     * @param operator 操作用户
     */
    function uploadLog(string memory deviceId, string memory opType, string memory logHash, string memory operator) public {
        uint256 logId = logs.length;
        logs.push(OperationLog({
            deviceId: deviceId,
            opType: opType,
            logHash: logHash,
            timestamp: block.timestamp,
            operator: operator
        }));
        // 关联设备与日志
        deviceLogIds[deviceId].push(logId);
        // 触发事件
        emit LogUploaded(logId, deviceId, opType, block.timestamp);
    }

    /**
     * 查询设备的所有日志ID
     * @param deviceId 设备ID
     * @return 日志ID列表
     */
    function getDeviceLogIds(string memory deviceId) public view returns (uint256[] memory) {
        return deviceLogIds[deviceId];
    }

    /**
     * 查询日志详情
     * @param logId 日志ID
     * @return 日志结构体
     */
    function getLog(uint256 logId) public view returns (OperationLog memory) {
        require(logId < logs.length, "Log does not exist");
        return logs[logId];
    }
}
