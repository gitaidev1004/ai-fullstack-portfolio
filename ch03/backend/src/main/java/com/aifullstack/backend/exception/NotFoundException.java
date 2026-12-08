package com.aifullstack.backend.exception;

/** 요청한 자원이 없을 때 */
public class NotFoundException extends RuntimeException {
    public NotFoundException(String message) {
        super(message);
    }
}
