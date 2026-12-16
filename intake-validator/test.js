const test = require("node:test");
const assert = require("node:assert");
const { validate, safeForLog } = require("./validator");

const good = { name: "Ana Test", email: "ana@example.com", phone: "604 555 0100", consent: true };

test("accepts a complete form", () => assert.deepStrictEqual(validate(good), []));
test("requires consent", () => assert.deepStrictEqual(validate({ ...good, consent: false }), ["consent"]));
test("masks the email", () => assert.deepStrictEqual(safeForLog(good), { email: "a***@example.com" }));
