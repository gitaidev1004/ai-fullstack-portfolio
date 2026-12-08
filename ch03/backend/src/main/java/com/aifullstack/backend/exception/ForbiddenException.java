package com.aifullstack.backend.exception;

/** 권한이 없을 때 */
public class ForbiddenException extends RuntimeException {
    public ForbiddenException(String message) {
        super(message);
    }
}
