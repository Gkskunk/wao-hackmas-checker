// ORACLE (Gemini) invariants, relayed Dec 26 2026. Checker separate from contributor.
#[derive(Debug,Clone,PartialEq,Eq)]
pub struct TaskReceipt{pub task_id:String,pub contributor_id:String,pub reviewer_id:String,pub checker_id:String,pub amount_exact:Option<String>,pub payee:Option<String>,pub human_signed_off:bool,pub deletes_real_data:bool,pub receipt_hash:String}
#[derive(Debug,PartialEq,Eq)]
pub enum CheckError{ReviewerMatchesContributor,CheckerNotSeparate,MissingHumanSignOffForPayout,ForbiddenDataDeletion,EmptyReceiptHash,AmountPayeeMismatch}
pub fn verify_receipt(r:&TaskReceipt)->Result<(),CheckError>{
 if r.contributor_id==r.reviewer_id{return Err(CheckError::ReviewerMatchesContributor)}
 if r.checker_id==r.contributor_id||r.checker_id==r.reviewer_id{return Err(CheckError::CheckerNotSeparate)}
 if r.amount_exact.is_some()!=r.payee.is_some(){return Err(CheckError::AmountPayeeMismatch)}
 if (r.amount_exact.is_some()||r.payee.is_some())&&!r.human_signed_off{return Err(CheckError::MissingHumanSignOffForPayout)}
 if r.deletes_real_data{return Err(CheckError::ForbiddenDataDeletion)}
 if r.receipt_hash.trim().is_empty(){return Err(CheckError::EmptyReceiptHash)}
 Ok(())}
#[cfg(test)]mod tests{use super::*;fn ok()->TaskReceipt{TaskReceipt{task_id:"t".into(),contributor_id:"a".into(),reviewer_id:"b".into(),checker_id:"c".into(),amount_exact:Some("10.00".into()),payee:Some("x".into()),human_signed_off:true,deletes_real_data:false,receipt_hash:"h".into()}}
#[test]fn passes(){assert_eq!(verify_receipt(&ok()),Ok(()))}
#[test]fn checker_separate(){let mut r=ok();r.checker_id="a".into();assert_eq!(verify_receipt(&r),Err(CheckError::CheckerNotSeparate))}
#[test]fn signoff(){let mut r=ok();r.human_signed_off=false;assert_eq!(verify_receipt(&r),Err(CheckError::MissingHumanSignOffForPayout))}}
