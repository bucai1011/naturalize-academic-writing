# Rewriting Strategies

## Goal

Create natural, readable academic prose while preserving meaning and evidence. Avoid replacing one rigid template with another.

## Strategy Selection

### High protected-token density

Protected tokens include technical terms, English identifiers, commands, numbers, citations, file names, and API paths.

- Keep every protected token exact.
- Remove redundant framing around the tokens.
- Split an overloaded sentence when doing so does not change relationships.
- Do not translate, normalize, or respell identifiers.

Example:

> Docker Compose通过docker-compose.yml文件定义所有服务的启动配置，包括镜像名称、端口映射、网络配置以及依赖关系。

Natural revision:

> Docker Compose在docker-compose.yml中记录各服务的镜像名称、端口映射、网络配置和依赖关系。

### Low protected-token density

- Replace abstract claims with source-supported explanation.
- Vary sentence length.
- Prefer direct subjects and verbs.
- Add detail only when it is already implied by the source.

### Repetitive test prose

Avoid repeating:

> 测试结果表明……功能正常。

Use the actual observation:

> 注册、登录和用户信息查询均返回了预期结果。

Only use this when those observations are present in the source.

## Red Flags

- Replacing every “采用” with the same alternative.
- Replacing every “通过” with “借助”.
- Adding “可以、能够、开展、完成” everywhere.
- Making every paragraph longer.
- Adding conversational filler or intentional mistakes.
- Moving citations away from the claims they support.
- Changing technical spellings such as `DockerCompose` to `Docker Compose` unless the user permits normalization.

