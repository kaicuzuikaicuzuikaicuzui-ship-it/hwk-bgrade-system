import {
  collection, doc, getDocs, addDoc, updateDoc, deleteDoc,
  query, where, orderBy, onSnapshot, writeBatch,
  Timestamp, serverTimestamp, getDoc
} from "firebase/firestore";
import { db } from "./firebase";
import { DEFECTS } from "../data/defects";
import { FOB_BGRADE_RATE } from "../data/constants";
import { getISOWeek, format } from "date-fns";

// ── B-Grade 입력 저장 (배치) ──────────────────────────────
export async function saveBGradeEntries(entries) {
  const batch = writeBatch(db);
  entries.forEach(entry => {
    const ref  = doc(collection(db, "bgrade_entries"));
    const defect = DEFECTS.find(d => d.no === Number(entry.defectNo));
    const dateObj = entry.date instanceof Date ? entry.date : new Date(entry.date);
    const fobImpact   = (entry.fobPrice || 0) * FOB_BGRADE_RATE;
    const totalFobCost = fobImpact * (entry.quantity || 0);
    batch.set(ref, {
      ...entry,
      date:         Timestamp.fromDate(dateObj),
      defectNameEn: defect?.en || "",
      ctq:          defect?.ctq || "",
      week:         `W${String(getISOWeek(dateObj)).padStart(2,"0")}`,
      month:        format(dateObj,"MMMM").toUpperCase(),
      year:         dateObj.getFullYear(),
      fobImpact,
      totalFobCost,
      createdAt:    serverTimestamp(),
      updatedAt:    serverTimestamp(),
    });
  });
  await batch.commit();
}

// ── B-Grade 조회 (날짜 범위 + 건물 필터) ─────────────────
export async function getBGradeEntries({ startDate, endDate, buildings = [] }) {
  const q = query(
    collection(db, "bgrade_entries"),
    where("date", ">=", Timestamp.fromDate(startDate)),
    where("date", "<=", Timestamp.fromDate(endDate)),
    orderBy("date", "desc")
  );
  const snap = await getDocs(q);
  let data = snap.docs.map(d => ({ id: d.id, ...d.data() }));
  if (buildings.length > 0) data = data.filter(e => buildings.includes(e.building));
  return data;
}

// ── 실시간 오늘 B-Grade (onSnapshot) ─────────────────────
export function subscribeTodayBGrade(callback) {
  const start = new Date(); start.setHours(0,0,0,0);
  const end   = new Date(); end.setHours(23,59,59,999);
  const q = query(
    collection(db, "bgrade_entries"),
    where("date", ">=", Timestamp.fromDate(start)),
    where("date", "<=", Timestamp.fromDate(end))
  );
  return onSnapshot(q, snap =>
    callback(snap.docs.map(d => ({ id: d.id, ...d.data() })))
  );
}

// ── 생산 스캔 저장 ────────────────────────────────────────
export async function saveDailyScan(data) {
  const dateObj = data.date instanceof Date ? data.date : new Date(data.date);
  return addDoc(collection(db, "daily_scans"), {
    ...data,
    date: Timestamp.fromDate(dateObj),
    createdAt: serverTimestamp(),
  });
}

// ── 생산 스캔 조회 ────────────────────────────────────────
export async function getDailyScans({ startDate, endDate }) {
  const q = query(
    collection(db, "daily_scans"),
    where("date", ">=", Timestamp.fromDate(startDate)),
    where("date", "<=", Timestamp.fromDate(endDate)),
    orderBy("date", "desc")
  );
  const snap = await getDocs(q);
  return snap.docs.map(d => ({ id: d.id, ...d.data() }));
}

// ── 실시간 오늘 스캔 ─────────────────────────────────────
export function subscribeTodayScans(callback) {
  const start = new Date(); start.setHours(0,0,0,0);
  const end   = new Date(); end.setHours(23,59,59,999);
  const q = query(
    collection(db, "daily_scans"),
    where("date", ">=", Timestamp.fromDate(start)),
    where("date", "<=", Timestamp.fromDate(end))
  );
  return onSnapshot(q, snap =>
    callback(snap.docs.map(d => ({ id: d.id, ...d.data() })))
  );
}

// ── 모델 마스터 ───────────────────────────────────────────
export async function getModels(activeOnly = true) {
  let q = collection(db, "models_master");
  if (activeOnly) q = query(q, where("isActive", "==", true));
  const snap = await getDocs(q);
  return snap.docs.map(d => ({ id: d.id, ...d.data() }));
}
export async function saveModel(data) {
  return addDoc(collection(db, "models_master"), {
    ...data, isActive: true, createdAt: serverTimestamp()
  });
}
export async function updateModel(id, data) {
  return updateDoc(doc(db, "models_master", id), {
    ...data, updatedAt: serverTimestamp()
  });
}
export async function toggleModelActive(id, isActive) {
  return updateDoc(doc(db, "models_master", id), { isActive, updatedAt: serverTimestamp() });
}

// ── B-Grade 결정 상태 업데이트 ───────────────────────────
export async function updateBGradeDecision(id, decision) {
  return updateDoc(doc(db, "bgrade_entries", id), {
    decision, updatedAt: serverTimestamp()
  });
}
